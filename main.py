from Pipeline import run_research_pipeline


def main():
    topic = input("\nEnter a research topic: ").strip()

    if not topic:
        print("Please enter a valid research topic.")
        return

    run_research_pipeline(topic)


if __name__ == "__main__":
    main()