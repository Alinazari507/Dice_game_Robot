import random
import time
from typing import Final

class WarehouseRobot:
    # Aufgabe: Baue deinen Roboter!
    # er hat einen Batterieladezustand, einen Namen und einen Zustand
    # Verwende die richtigen Typen (Primitive)
    def __init__(self, name: str, energy_level: int = 100) -> None: # __init__ ist Konstruktor einer Python-Klasse (=Entität)
        self._name: Final[str] = name # gehört zur inneren Klasse / "protected"
        self._energy_level: int = energy_level
        self._is_active: bool = True
        # Robotor sagt, er ist da und sagt auch seinen Namen. Er teilt seinen Batteriladestand mit
        print(f"🤖 Hallo. Ich bin bereit. Mein Name ist {self._name}. Mein Ladestand beträgt {self._energy_level}%")

    # Funktionen -> Pakete sortieren
    # Schritt 1 einfache Abfragen
    # Schritt 2 Bubble Sort
    def sort_packages(self) -> None:
        # Ist Roboter aktiv?
        if not self._is_active:
            print(f"{self._name} ist inaktiv!")
            return

        # Arbeit kostet zufälligen Prozentwert
        energy_cost: int = random.randint(5,15)

        if self._energy_level >= energy_cost:
            self._energy_level -= energy_cost
            print(f"{self._name} hat Paket sortiert. Energiekosten: {energy_cost}%. Rest-Batterie: {self._energy_level}%")
        else:
            print(f"{self._name} zu wenig Batterie für Sortieren. Bedarf: {energy_cost}%. Batteriestand: {self._energy_level}%")
            self._shutdown()

    def _shutdown(self) -> None:
        self._is_active = False
        print(f"{self._name} hat sich ausgeschaltet. Bitte aufladen!")

    def recharge(self) -> None:
        ladezeit = random.randint(1, 5)
        print(f"⚡ {self._name} wird geladen... (Dauer: {ladezeit} Sek.)")
        time.sleep(ladezeit)
        self._energy_level = 100
        self._is_active = True
        print(f"🔋 Aufladen beendet. {self._name} ist wieder bereit!")
# --- Hauptprogramm ---
if __name__ == "__main__":
    my_robot = WarehouseRobot("Wall-E")
    packages_sorted: int = 0

    # Hausaufgabe: Zeitlimit für die Schicht (60 Sekunden)
    start_time = time.time()
    max_shift_time = 60

    while True:
        # 1. Schichtzeit prüfen
        elapsed_time = time.time() - start_time
        if elapsed_time > max_shift_time:
            print(f"\n⏱️ Schichtende! {max_shift_time} Sekunden sind um.")
            break

        # 2. Überhitzungsschutz (10% Chance)
        if random.random() <= 0.10:
            print(f"🔥 Notaus! {my_robot._name} überhitzt!")
            break

        # 3. Arbeitslogik
        if my_robot._is_active:
            my_robot.sort_packages()
            packages_sorted += 1
            print(f"📊 Gesamt sortiert: {packages_sorted}")
        else:
            # Automatisches Aufladen wenn inaktiv
            my_robot.recharge()

        time.sleep(1)

    print(f"\n--- WORKSHOP ZU ENDE ---")
    print(f"Gesamt-Pakete: {packages_sorted}")
    print(f"Arbeitszeit: {round(time.time() - start_time, 2)} Sek.")