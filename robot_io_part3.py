"""
Arbeitsblatt 3: Das XML AddOn
Dein Ziel: XML-Unterstützung integrieren. Hier nutzen wir kein.dump(), sondern bauen einen Baum (Tree).
"""
# TODO 1: Importiere das Modul für XML
import xml.etree.ElementTree as ET

# (Kopiere deinen Code aus Arbeitsblatt 2 hierher)

# TODO 2: Erweitere das Enum 'SaveFormat' um den Wert XML = "xml".

# TODO 3: Erweitere die Methode 'save_state' um den XML-Schacht
# case SaveFormat.XML:
#    1. Erstelle die Wurzel des Baums: root = ET.Element("RobotState")
#    2. Hänge für jeden Wert in deinem 'state' Dictionary einen Ast an:
#       ET.SubElement(root, "Name").text = str(state["name"])
#       ET.SubElement(root, "Battery").text = str(state["battery"])
#       ET.SubElement(root, "PackagesSorted").text = str(state["packages_sorted"])
#    3. Mache einen Baum daraus: tree = ET.ElementTree(root)
#    4. Schreibe ihn in die Datei: tree.write(full_filename, encoding="utf-8")

# Teste in der __main__ Ausführung deinen neuen Code:
# bot.save_state("savegame", SaveFormat.XML)
