import ifcopenshell
ifc_file = ifcopenshell.open("AC20-FZK-Haus.ifc")
print("IFC File Loaded:", ifc_file.schema)

projects = ifc_file.by_type("IfcProject")

if projects:
    project = projects[0]
    print("Project Name:", project.Name)
else:
    print("No IfcProject found.")


stairs = ifc_file.by_type("Ifcstair")
print(f"Number of stairs: {len(stairs)}")

for stair in stairs:
    print(stair.GlobalId, stair.Name)

slabs = ifc_file.by_type ("IfcSlab")
print(f"Number of Slabs: {len(slabs)}")

for i, slab in enumerate(slabs,1):
    slab.Name = f"Renamed_Slab_{i}"
    print(f"Updated Slab: {slab.GlobalId} -> {slab.Name}")


project = ifc_file.by_type("IfcProject")[0]
for site in project.IsDecomposedBy[0].RelatedObjects:
    for building in site.IsDecomposedBy[0].RelatedObjects:
        for storey in building.IsDecomposedBy[0].RelatedObjects:
            print("Storey", storey.Name, "Elevation", storey.Elevation)


types = set(el.is_a() for el in ifc_file)
print("Object types in file:", types)

ifc_file.write("AC20-FZK-Haus_renamed.ifc")
print("Saved renamed slabs to: AC20-FZK-Haus_renamed.ifc")