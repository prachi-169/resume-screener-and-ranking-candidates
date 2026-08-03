
def precision_at_k(df, actual_label, k=10):

    top = df.head(k)

    correct = (top["Actual"] == actual_label).sum()

    return correct / k

def recall_at_k(df, actual_label, k=10):

    total_relevant = (df["Actual"] == actual_label).sum()

    if total_relevant == 0:
        return 0

    top = df.head(k)

    retrieved = (top["Actual"] == actual_label).sum()

    return retrieved / total_relevant