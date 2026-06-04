import csv
import xml.etree.ElementTree as ET


def csv_to_xml(csv_file, xml_file):
    root = ET.Element("users")

    with open(csv_file, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            user = ET.SubElement(root, "user")

            ET.SubElement(user, "id").text = row["id"]
            ET.SubElement(user, "firstname").text = row["firstname"]
            ET.SubElement(user, "lastname").text = row["lastname"]
            ET.SubElement(user, "email").text = row["email"]
            ET.SubElement(user, "password").text = row["password"]

    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")
    tree.write(xml_file, encoding="utf-8", xml_declaration=True)


csv_to_xml("users.csv", "users.xml")
print("users.xml generated successfully")
