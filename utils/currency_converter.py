
import requests


class CurrencyConverter:
    def __init__(self, api_key=None):
        self.base_url = "https://api.frankfurter.app"

    def convert(
        self,
        amount: float,
        from_currency: str,
        to_currency: str
    ):
        """Convert currency using the free Frankfurter API."""

        if amount < 0:
            raise ValueError("Amount cannot be negative.")

        from_currency = from_currency.upper().strip()
        to_currency = to_currency.upper().strip()

        if from_currency == to_currency:
            return amount

        url = f"{self.base_url}/latest"

        params = {
            "from": from_currency,
            "to": to_currency
        }

        try:
            response = requests.get(
                url,
                params=params,
                timeout=15
            )

            response.raise_for_status()
            data = response.json()

            rates = data.get("rates", {})

            if to_currency not in rates:
                raise ValueError(
                    f"Exchange rate for {to_currency} not available."
                )

            return round(amount * rates[to_currency], 2)

        except requests.RequestException as e:
            raise ValueError(
                f"Currency conversion service failed: {e}"
            )
