from abc import ABC, abstractmethod


class IPaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CreditCardPayment(IPaymentStrategy):
    def __init__(self, card_number, card_holder):
        self.card_number = card_number
        self.card_holder = card_holder

    def pay(self, amount):
        print(f"Оплата {amount}$ банковской картой {self.card_number} ({self.card_holder}) выполнена.")


class PayPalPayment(IPaymentStrategy):
    def __init__(self, email):
        self.email = email

    def pay(self, amount):
        print(f"Оплата {amount}$ через PayPal ({self.email}) выполнена.")


class CryptoPayment(IPaymentStrategy):
    def __init__(self, wallet_address):
        self.wallet_address = wallet_address

    def pay(self, amount):
        print(f"Оплата {amount}$ криптовалютой с кошелька {self.wallet_address} выполнена.")


class PaymentContext:
    def __init__(self, strategy=None):
        self._strategy = strategy

    def set_strategy(self, strategy):
        self._strategy = strategy

    def execute_payment(self, amount):
        if not self._strategy:
            print("Стратегия оплаты не выбрана.")
        else:
            self._strategy.pay(amount)


class IObserver(ABC):
    @abstractmethod
    def update(self, currency, rate):
        pass


class ISubject(ABC):
    @abstractmethod
    def attach(self, observer):
        pass

    @abstractmethod
    def detach(self, observer):
        pass

    @abstractmethod
    def notify(self, currency, rate):
        pass


class CurrencyExchange(ISubject):
    def __init__(self):
        self._observers = []
        self._rates = {}

    def attach(self, observer):
        self._observers.append(observer)

    def detach(self, observer):
        self._observers.remove(observer)

    def set_rate(self, currency, rate):
        self._rates[currency] = rate
        self.notify(currency, rate)

    def notify(self, currency, rate):
        for observer in self._observers:
            observer.update(currency, rate)


class BankObserver(IObserver):
    def update(self, currency, rate):
        print(f"Банк получил обновление: {currency} = {rate}")


class InvestorObserver(IObserver):
    def update(self, currency, rate):
        print(f"Инвестор анализирует курс {currency}: {rate}")


class ExchangeOfficeObserver(IObserver):
    def update(self, currency, rate):
        print(f"Обменный пункт обновил курс {currency} до {rate}")


if __name__ == "__main__":
    print("=== Strategy Pattern: Оплата ===")
    context = PaymentContext()

    print("1 - Банковская карта")
    print("2 - PayPal")
    print("3 - Криптовалюта")

    choice = input("Выберите способ оплаты: ")
    amount = float(input("Введите сумму оплаты: "))

    if choice == "1":
        card_number = input("Введите номер карты: ")
        card_holder = input("Введите имя владельца: ")
        context.set_strategy(CreditCardPayment(card_number, card_holder))
    elif choice == "2":
        email = input("Введите email PayPal: ")
        context.set_strategy(PayPalPayment(email))
    elif choice == "3":
        wallet = input("Введите адрес криптокошелька: ")
        context.set_strategy(CryptoPayment(wallet))
    else:
        print("Неверный выбор")

    context.execute_payment(amount)

    print("\n=== Observer Pattern: Курс валют ===")
    exchange = CurrencyExchange()

    bank = BankObserver()
    investor = InvestorObserver()
    office = ExchangeOfficeObserver()

    exchange.attach(bank)
    exchange.attach(investor)
    exchange.attach(office)

    exchange.set_rate("USD", 480)
    exchange.set_rate("EUR", 520)

    exchange.detach(investor)

    exchange.set_rate("USD", 490)