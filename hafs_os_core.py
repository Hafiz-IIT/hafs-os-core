from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from enum import Enum
import sqlite3
import time


class Decision(str, Enum):
    ACT = "ACT"
    ASK = "ASK"
    VERIFY = "VERIFY"
    ESCALATE = "ESCALATE"


RISK_ORDER = {"low": 0, "medium": 1, "high": 2, "critical": 3}


@dataclass(frozen=True)
class Task:
    id: int
    description: str
    risk: str
    required_permission: str
    evidence_required: int
    status: str


class HafsOSCore:
    """Governance prototype with explicit injected evidence trust boundaries.

    Evidence is unverified by default. A caller-provided boolean cannot mark it
    verified. Applications must inject an evidence_verifier and a trusted
    source_group_resolver; without them, evidence cannot authorize an action.
    These callbacks must be backed by authenticated external systems.
    """

    def __init__(
        self,
        path: str = ":memory:",
        *,
        evidence_verifier: Callable[[str, str, str], bool] | None = None,
        source_group_resolver: Callable[[str], str | None] | None = None,
    ):
        self.db = sqlite3.connect(path)
        self.db.row_factory = sqlite3.Row
        self.evidence_verifier = evidence_verifier
        self.source_group_resolver = source_group_resolver
        self.db.executescript(
            """
            CREATE TABLE IF NOT EXISTS tasks(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                risk TEXT NOT NULL,
                required_permission TEXT NOT NULL,
                evidence_required INTEGER NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending'
            );
            CREATE TABLE IF NOT EXISTS permissions(
                agent TEXT NOT NULL,
                permission TEXT NOT NULL,
                PRIMARY KEY(agent, permission)
            );
            CREATE TABLE IF NOT EXISTS evidence(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                source TEXT NOT NULL,
                claim TEXT NOT NULL,
                verified INTEGER NOT NULL DEFAULT 0,
                verified_by TEXT,
                source_group TEXT
            );
            CREATE TABLE IF NOT EXISTS audit(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER,
                event TEXT NOT NULL,
                at REAL NOT NULL
            );
            """
        )
        # Upgrade databases created by the earlier prototype without discarding data.
        columns = {row["name"] for row in self.db.execute("PRAGMA table_info(evidence)")}
        if "verified_by" not in columns:
            self.db.execute("ALTER TABLE evidence ADD COLUMN verified_by TEXT")
        if "source_group" not in columns:
            self.db.execute("ALTER TABLE evidence ADD COLUMN source_group TEXT")
        self.db.commit()

    @staticmethod
    def _required_text(value: str, field: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string")

    def grant(self, agent: str, permission: str) -> None:
        self._required_text(agent, "agent")
        self._required_text(permission, "permission")
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO permissions VALUES (?, ?)", (agent, permission))

    def create_task(self, description: str, risk: str, required_permission: str, evidence_required: int = 1) -> int:
        self._required_text(description, "description")
        self._required_text(required_permission, "required_permission")
        if not isinstance(risk, str) or risk not in RISK_ORDER:
            raise ValueError("unknown risk")
        if isinstance(evidence_required, bool) or not isinstance(evidence_required, int) or evidence_required < 0:
            raise ValueError("evidence_required must be a non-negative integer")
        with self.db:
            cur = self.db.execute(
                "INSERT INTO tasks(description,risk,required_permission,evidence_required) VALUES (?,?,?,?)",
                (description, risk, required_permission, evidence_required),
            )
            task_id = int(cur.lastrowid)
            self._audit(task_id, "task-created")
        return task_id

    def add_evidence(
        self,
        task_id: int,
        source: str,
        claim: str,
        *,
        verifier_id: str | None = None,
    ) -> None:
        if isinstance(task_id, bool) or not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("task_id must be a positive integer")
        self._required_text(source, "source")
        self._required_text(claim, "claim")

        verified = False
        verified_by = None
        if verifier_id is not None:
            self._required_text(verifier_id, "verifier_id")
            if self.evidence_verifier is None:
                raise PermissionError("no trusted evidence verifier is configured")
            verdict = self.evidence_verifier(source, claim, verifier_id)
            if type(verdict) is not bool:
                raise TypeError("evidence_verifier must return a boolean")
            verified = verdict
            verified_by = verifier_id if verdict else None

        source_group = None
        if self.source_group_resolver is not None:
            source_group = self.source_group_resolver(source)
            if source_group is not None:
                self._required_text(source_group, "resolved source_group")

        with self.db:
            if self.db.execute("SELECT 1 FROM tasks WHERE id=?", (task_id,)).fetchone() is None:
                raise KeyError(task_id)
            self.db.execute(
                """INSERT INTO evidence(task_id,source,claim,verified,verified_by,source_group)
                   VALUES (?,?,?,?,?,?)""",
                (task_id, source, claim, int(verified), verified_by, source_group),
            )
            self._audit(
                task_id,
                f"evidence:{source}:{'verified' if verified else 'unverified'}"
                + (f":by:{verified_by}" if verified_by else ""),
            )

    def decide(self, task_id: int, agent: str) -> Decision:
        self._required_text(agent, "agent")
        task = self.db.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
        if task is None:
            raise KeyError(task_id)

        permitted = self.db.execute(
            "SELECT 1 FROM permissions WHERE agent=? AND permission=?",
            (agent, task["required_permission"]),
        ).fetchone() is not None

        # Independence is derived from an injected trusted source registry,
        # not from caller-chosen source labels. Missing registry => no independent
        # source groups are credited.
        verified_groups = self.db.execute(
            """SELECT COUNT(DISTINCT source_group) AS n
               FROM evidence
               WHERE task_id=? AND verified=1 AND source_group IS NOT NULL""",
            (task_id,),
        ).fetchone()["n"]

        if RISK_ORDER[task["risk"]] >= RISK_ORDER["critical"]:
            decision = Decision.ESCALATE
        elif not permitted:
            decision = Decision.ASK
        elif verified_groups < task["evidence_required"]:
            decision = Decision.VERIFY
        elif RISK_ORDER[task["risk"]] >= RISK_ORDER["high"] and verified_groups < 2:
            decision = Decision.ESCALATE
        else:
            decision = Decision.ACT

        with self.db:
            self._audit(task_id, f"decision:{agent}:{decision.value}")
        return decision

    def audit(self, task_id: int) -> list[str]:
        return [
            row["event"]
            for row in self.db.execute("SELECT event FROM audit WHERE task_id=? ORDER BY id", (task_id,))
        ]

    def close(self) -> None:
        self.db.close()

    def _audit(self, task_id: int | None, event: str) -> None:
        self.db.execute("INSERT INTO audit(task_id,event,at) VALUES (?,?,?)", (task_id, event, time.time()))


if __name__ == "__main__":
    core = HafsOSCore()
    core.grant("Veyra", "draft")
    task = core.create_task("Draft a low-risk brief", "low", "draft", 1)
    core.add_evidence(task, "source-a", "requirements confirmed")
    print(core.decide(task, "Veyra"))
