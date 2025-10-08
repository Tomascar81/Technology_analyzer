from dataclasses import dataclass
import numpy as np

@dataclass
class RecOutput:
label: str
score: float
reasons: list[str]


def recommend(prob_pos: float, price: float, price_peers: list[float] | None = None,
aspects: list[str] | None = None) -> RecOutput:
reasons: list[str] = []

s = prob_pos
reasons.append(f"Sentimiento estimado positivo={prob_pos:.2f}")

if price_peers:
median_peer = float(np.median(price_peers))
rel = (median_peer - price) / max(median_peer, 1e-6)
s += 0.2 * np.clip(0.5 + rel, 0, 1)
reasons.append(f"Precio vs pares: mediana={median_peer:.0f}, tu precio={price:.0f}")

aspects = aspects or []
if "battery" in aspects or "performance" in aspects:
s += 0.05
reasons.append("Aspectos clave detectados: " + ", ".join(aspects))

s = float(np.clip(s, 0, 1))

if s >= 0.7:
label = "BUY"
elif s >= 0.5:
label = "WAIT"
else:
label = "AVOID"

return RecOutput(label=label, score=s, reasons=reasons)