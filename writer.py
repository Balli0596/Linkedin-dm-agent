import pandas as pd


def save_results(results):

    df = pd.DataFrame(results)

    df.to_csv(
        "outputs/generated_messages.csv",
        index=False
    )

    print("Results saved.")