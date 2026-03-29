import torch

MODEL_PATH = "./model"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
