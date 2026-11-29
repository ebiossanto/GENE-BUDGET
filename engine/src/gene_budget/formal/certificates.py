from __future__ import annotations

import hashlib
import json
from dataclasses import asdict

from .verifier import VerificationResult


def make_certificate(result:VerificationResult,metadata:dict|None=None)->dict:
    payload={"schema":"gene-budget-certificate/v1","result":asdict(result),"metadata":metadata or {}}
    canonical=json.dumps(payload,sort_keys=True,separators=(",",":")); payload["sha256"]=hashlib.sha256(canonical.encode()).hexdigest()
    return payload
