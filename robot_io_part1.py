import random
import json
import yaml  # Import für Arbeitsblatt 2
import xml.etree.ElementTree as ET  # Import für Arbeitsblatt 3
from enum import Enum
from typing import Final, Any

# TODO 1: Erstelle ein Enum namens 'SaveFileFormat'
class SaveFileFormat(Enum):
    JSON = "json"
    YAML = "yaml"
    XML = "xml"

class WarehouseRobot:
    def __init__(self, name: str, max_battery: int = 100) -> None:
        self._name: Final[str] = name
        self._battery: int = max_battery
        self._is_active: bool = True
        self._packages_sorted: int = 0

    def sort_packages(self) -> None:
        if not self._is_active:
            print("🪫 Akku leer oder Roboter inaktiv.")
            return
        cost = random.randint(10, 25)
        if self._battery >= cost:
            self._battery -= cost
            self._packages_sorted += 1
            print(f"✅ Paket sortiert. Akku: {self._battery}%")
        else:
            self._is_active = False
            print("🪫 Akku leer!")

    def save_state(self, base_filename: str, format_type: SaveFileFormat) -> None:
        """Speichert den Zustand auf der Festplatte."""
        # TODO 2: Erstelle ein Dictionary 'state' (Telefonbuch)
        state: dict[str, Any] = {
            "name": self._name,
            "battery": self._battery,
            "packages_sorted": self._packages_sorted
        }

        full_filename = f"{base_filename}.{format_type.value}"

        # TODO 3: Baue die Postweiche (Match-Case)
        match format_type:
            case SaveFileFormat.JSON:
                with open(full_filename, 'w') as file:
                    json.dump(state, file, indent=4)
                print(f"✅ Write successful: {full_filename}")

            case SaveFileFormat.YAML:
                with open(full_filename, 'w') as file:
                    yaml.dump(state, file, default_flow_style= False)
                print(f"✅ YAML Write successful: {full_filename}")
            case SaveFileFormat.XML:
                root = ET.Element("RobotState")
                ET.SubElement(root, "name").text = str(state["name"])
                ET.SubElement(root, "Battery").text = str(state["battery"])
                ET.SubElement(root, "pachages_sorted").text = str(state["packages_sorted"])

                tree = ET.ElementTree(root)
                tree.write(full_filename, encoding="utf-8", xml_declaration= True)
                print(f"✅ XML Write successful: {full_filename}")

            case _:
                print(f"❌ Unbekannter Dateityp: {format_type}")

    def load_state(self, filename: str) -> None:
        """Lädt den Zustand aus einer Datei (Sicherheitsnetz)."""
        # TODO 4: Baue ein Sicherheitsnetz (try-except Block)!
        try:
            # PLAN A: Datei lesen
            with open(filename, 'r') as file:
                if filename.endswith(".json"):
                    state = json.load(file)
                    self._battery = state.get("battery", 100)
                    self._packages_sorted = state.get("packages_sorted", 0)
                    print(f"📖 State loaded! Previously sorted: {self._packages_sorted}. Battery-level: {self._battery}%")

        except FileNotFoundError:
            # PLAN B: Nette Warnung statt Absturz
            print("⚠️ Tagebuch fehlt (FileNotFound), starte neu mit Standardwerten.")
        except Exception as e:
            print(f"❌ Ein unerwarteter Fehler ist aufgetreten: {e}")

if __name__ == "__main__":
    bot = WarehouseRobot("Wall-E")

    # 1. Lade das Gedächtnis
    bot.load_state("savegame.json")

    # 2. Arbeite
    bot.sort_packages()
    bot.sort_packages()

    # 3. Speichere den neuen Zustand in allen Formaten
    bot.save_state("savegame", SaveFileFormat.JSON)
    bot.save_state("savegame", SaveFileFormat.YAML)
    bot.save_state("savegame", SaveFileFormat.XML)
