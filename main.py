from pprint import pprint

from src.agent import run_agent


def main():
    print("AI Task Execution Agent")
    print("-" * 30)

    user_request = input("What do you want the agent to do? ")

    response = run_agent(user_request)

    print("\nFinal Summary")
    print("-" * 30)
    pprint(response)


if __name__ == "__main__":
    main()