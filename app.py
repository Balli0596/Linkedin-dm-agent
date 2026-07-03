from graph import graph

from reader import load_profiles

from writer import save_results

results = []

urls = load_profiles(
    "data/profiles.csv"
)

for url in urls:

    print(f"\nProcessing {url}")

    state = {

        "linkedin_url": url,

        "name": "",

        "headline": "",

        "about": "",

        # "recent_posts": "",

        "prompt": "",

        "generated_dm": "",

        "score": 0,

        "status": ""

    }

    output = graph.invoke(state)
    print("\nGenerated DM:\n")
    print(output["generated_dm"])

    results.append({

        "Name": output["name"],

        "LinkedIn URL": url,

        "Headline": output["headline"],

        "Generated DM": output["generated_dm"]

    })

save_results(results)