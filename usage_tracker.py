class UsageTracker:

    def __init__(self):
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_tokens = 0

    def record(self, usage):
        self.total_input_tokens += usage.prompt_token_count or 0
        self.total_output_tokens += usage.candidates_token_count or 0
        self.total_tokens += usage.total_token_count or 0

    def report(self):
        print("\n==============================")
        print("       USAGE REPORT")
        print("==============================")

        print(
            f"Input Tokens:  {self.total_input_tokens}"
        )

        print(
            f"Output Tokens: {self.total_output_tokens}"
        )

        print(
            f"Total Tokens:  {self.total_tokens}"
        )