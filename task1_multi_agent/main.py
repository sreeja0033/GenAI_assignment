from orchestrator import run_orchestrator

def main():
    print("=== Company Intelligence Multi-Agent System ===")
    company = input("Enter a company name (e.g., OpenAI, Tesla): ").strip()
    report = run_orchestrator(company)
    print("\n=== Final Analysis ===\n")
    print(report)


if __name__ == "__main__":
    main()
