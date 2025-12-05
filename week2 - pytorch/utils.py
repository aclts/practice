import torch
import random,os

def set_seed(seed=42):
    random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)

def accuracy(pred_logits, targets):
    preds = pred_logits.argmax(dim=1)
    print(preds)
    correct = preds==targets
    print(correct)
    # sum = 0
    # for x in correct:
    #     sum+=x
    sum= int(correct.sum())
    print(sum)
    acc = sum/preds.shape[0]*100
    return acc

if __name__ == "__main__":

    pred_logits = torch.tensor([
        [0.9, 0.01, 0.05], # Prediction: Class 0
        [0.1, 0.8, 0.02],  # Prediction: Class 1
        [0.3, 0.2, 0.5],   # Prediction: Class 2
        [0.7, 0.1, 0.2]    # Prediction: Class 0
    ], dtype=torch.float32)

    targets = torch.tensor([0, 0, 2, 1], dtype=torch.long)

    print(accuracy(pred_logits, targets), "%")


    x = torch.randn(3, 4)
    w = torch.randn(4, 5)
    y = x @ w
    print(x.shape,w.shape,y.shape)
