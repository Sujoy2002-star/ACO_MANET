from experiment_runner import ExperimentRunner


def main():

    print()
    print("====================================================")
    print(" Enhanced ARA Research Evaluation Framework ")
    print("====================================================")
    print()

    TOTAL_RUNS = 100

    runner = ExperimentRunner()

    runner.total_runs = TOTAL_RUNS


    runner.run_experiment()

    print()
    print("====================================================")
    print(" RESEARCH EVALUATION COMPLETED ")
    print("====================================================")

    print()
    print("Generated Files:")

    print("  experiment_results.csv")
    print("  experiment_results.xlsx")

    print()
    print("Research Tables Generated")

    print("Performance Summary Generated")

    print("Comparison Table Generated")

    print("Graphs Generated")

    print()

    print("Project Ready for Research Paper Submission")

    print()


if __name__ == "__main__":

    main()