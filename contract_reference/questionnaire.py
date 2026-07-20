"""Interactive Q&A to build a ContractContext for either the buying path
(contract_type == "Vendor") or the selling path (contract_type == "Customer").
"""

from .models import ContractContext

_CONTRACT_TYPES = ["Vendor", "Customer"]
_SOFTWARE_TYPES = ["Enterprise", "Critical Infrastructure", "AI-enabled", "SaaS"]
_LICENSING_MODELS = ["Perpetual", "SaaS", "Subscription"]
_CUSTOMER_TYPES = ["Enterprise", "Critical Infrastructure", "SMB"]


class ContractQuestionnaire:
    """Interactive Q&A to determine contract context. Injectable
    input/print for testing and non-interactive use."""

    def __init__(self, input_fn=input, print_fn=print):
        self._input = input_fn
        self._print = print_fn

    def ask_user(self) -> ContractContext:
        self._print("=== SOFTWARE LICENSING CONTRACT REFERENCE ===\n")

        product_name = self._input("Product/software name: ").strip()

        self._print("\nAre you:")
        self._print("1. Acquiring software from a vendor (BUYING)")
        self._print("2. Licensing your software to customers (SELLING)")
        contract_type = self._select(self._input("Select (1-2): "), _CONTRACT_TYPES, "Vendor")

        context = ContractContext(contract_type=contract_type, product_name=product_name)

        if contract_type == "Vendor":
            self._print("\nWhat type of software are you acquiring?")
            self._print("1. Enterprise software (standard business software)")
            self._print("2. Critical infrastructure (safety-critical, highly dependent)")
            self._print("3. AI-enabled software")
            self._print("4. SaaS platform (cloud-hosted)")
            context.software_type = self._select(
                self._input("Select (1-4): "), _SOFTWARE_TYPES, "Enterprise"
            )
        else:
            self._print("\nWhat's your licensing model?")
            self._print("1. Perpetual license (buy once, own forever)")
            self._print("2. SaaS (you host, customer accesses via cloud)")
            self._print("3. Subscription (annual fee, includes updates)")
            context.licensing_model = self._select(
                self._input("Select (1-3): "), _LICENSING_MODELS, "Perpetual"
            )

            self._print("\nWhat type of customer?")
            self._print("1. Enterprise/Standard")
            self._print("2. Critical infrastructure operator (OES, safety-critical)")
            self._print("3. SMB/Small business")
            context.customer_type = self._select(
                self._input("Select (1-3): "), _CUSTOMER_TYPES, "Enterprise"
            )

        context.handles_industrial_data = self._ask_yes_no(
            "\nDoes the software handle industrial/operational data? "
            "(e.g. sensor readings, operational metrics)"
        )
        context.has_ai = self._ask_yes_no("\nDoes the software include AI/ML components?")

        raw_countries = self._input("\nTarget markets? (comma-separated, e.g. EU, US, Asia): ").strip()
        context.target_countries = [c.strip() for c in raw_countries.split(",") if c.strip()]

        if contract_type == "Vendor":
            context.support_duration_years = self._safe_int(
                self._input("\nHow long must the vendor support this software? (years): ")
            )

        return context

    def _ask_yes_no(self, question: str) -> bool:
        answer = self._input(f"{question} (yes/no): ").strip().lower()
        return answer in ("y", "yes")

    @staticmethod
    def _select(choice: str, options, default: str) -> str:
        try:
            index = int(choice) - 1
            if 0 <= index < len(options):
                return options[index]
        except (ValueError, TypeError):
            pass
        return default

    @staticmethod
    def _safe_int(value: str) -> int:
        try:
            return int(value)
        except (ValueError, TypeError):
            return 0
