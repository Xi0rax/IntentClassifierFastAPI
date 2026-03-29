from typing import Tuple, List

import torch
from transformers import PreTrainedTokenizerBase, PreTrainedModel


def predict_intent(
        text: str,
        tokenizer: PreTrainedTokenizerBase,
        model: PreTrainedModel,
        device: str = "cpu"
) -> Tuple[int, float, List[List[float]]]:
    inputs = tokenizer(
        text,
        return_tensors="pt",
        padding=True,
        truncation=True,
        max_length=128
    )

    inputs = {k: v.to(device) for k, v in inputs.items()}

    with torch.no_grad():
        outputs = model(**inputs)
        probs = torch.softmax(outputs.logits, dim=-1)

    predicted_class = int(probs.argmax(dim=-1).item())
    confidence = float(probs[0, predicted_class].item())
    probabilities = probs.cpu().tolist()

    return predicted_class, confidence, probabilities
