from abc import ABC, abstractmethod

class MethodePaiement(ABC):
    @abstractmethod
    def payer(self, montant):
        pass

class CarteCredit(MethodePaiement):
    def payer(self, montant):
        print(f"Paiement {montant} par carte")

class Paypal (MethodePaiement):
    def payer(self, montant):
        print(f"Paiement {montant} par carte")

