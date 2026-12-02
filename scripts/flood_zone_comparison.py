#---------------------------------------------------------------------------------------
# Name:        Final Script - Flood Zone Comparison
# Purpose:
# Author:      Sadie Lockwood
#---------------------------------------------------------------------------------------

import arcpy

arcpy.env.overwriteOutput = True
workspace = arcpy.GetParameterAsText(0)

# Input parameters

watershedA = arcpy.GetParameterAsText(1) # input Watershed A feature layer
watershedB = arcpy.GetParameterAsText(2) # input Watershed B feature layer
floodHazardZones = arcpy.GetParameterAsText(3) # input FEMA flood zones feature layer

# Function to calculate total watershed area in square kilometers

def calculateArea(watershed):
    with arcpy.da.SearchCursor(watershed, ["SHAPE@"]) as cursor:
        for row in cursor:
            area = row[0].getArea("GEODESIC", "SQUAREKILOMETERS")
            return area

areaWatershedA = calculateArea(watershedA)
areaWatershedB = calculateArea(watershedB)

# Clip FEMA flood zones to each watershed

outputA = workspace + r"\floodZonesA"
outputB = workspace + r"\floodZonesB"

arcpy.analysis.Clip(floodHazardZones, watershedA, outputA)
arcpy.analysis.Clip(floodHazardZones, watershedB, outputB)

arcpy.AddMessage("FEMA flood zones clipped to both watersheds.")

# Calculate the area of each clipped FEMA polygon in square kilometers.

# Add a field called Area_km2 with type double and area (geodesic) in sq. km.

for clippedFc in [outputA, outputB]:
    # Add an area field
    arcpy.management.AddField(
        clippedFc,
        "Area_km2",
        "DOUBLE"
    )

    #Calculate geodesic area in square kilometers
    arcpy.management.CalculateGeometryAttributes(
        clippedFc,
        [["Area_km2", "AREA_GEODESIC"]],
        area_unit="SQUARE_KILOMETERS"
    )

arcpy.AddMessage("Calculated area for all clipped FEMA polygons.")

# Summarize area by FEMA flood zone

summaryZoneA = r"memory\summaryZoneA"
summaryZoneB = r"memory\summaryZoneB"

arcpy.analysis.Statistics(outputA, summaryZoneA, [["Area_km2", "SUM"]], ["FLD_ZONE"])

arcpy.analysis.Statistics(outputB, summaryZoneB, [["Area_km2", "SUM"]], ["FLD_ZONE"])

arcpy.AddMessage("Summarized flood-zone areas for both watersheds.")

# Calculate percentage of each watershed covered by each flood zone

# Add percentage fields to each flood zone summary

arcpy.management.AddField(summaryZoneA, "Pct_Area", "DOUBLE")
arcpy.management.AddField(summaryZoneB, "Pct_Area", "DOUBLE")

# Function to calculate flood-zone percentages

def calculate_percentage(summary_table, watershed_area):
    with arcpy.da.UpdateCursor(
        summary_table, ["SUM_Area_km2", "Pct_Area"]
    ) as cursor:
        for row in cursor:
            row[1] = (row[0] / watershed_area) * 100
            cursor.updateRow(row)

calculate_percentage(summaryZoneA, areaWatershedA)
calculate_percentage(summaryZoneB, areaWatershedB)

arcpy.AddMessage("Calculated flood-zone percentages for both watersheds.")

# Create a comparison table

# Set to path of project's geodatabase
comparison_table = workspace + r"\floodZoneComparison"

# Read study area 1 summary into a dictionary

aAreas = {}
with arcpy.da.SearchCursor(
    summaryZoneA, ["FLD_ZONE", "SUM_Area_km2", "Pct_Area"]) as cursor:
        for zone, area, pct in cursor:
            aAreas[zone] = (area, pct)

# Read study area 2 summary into a dictionary

bAreas = {}
with arcpy.da.SearchCursor(
    summaryZoneB, ["FLD_ZONE", "SUM_Area_km2", "Pct_Area"]) as cursor:
        for zone, area, pct in cursor:
            bAreas[zone] = (area, pct)

# Combine all flood-zone categories from both watersheds

allZones = sorted(set(aAreas.keys()) | set(bAreas.keys()))

# Create the comparison table
if arcpy.Exists(comparison_table):
    arcpy.management.Delete(comparison_table)

arcpy.management.CreateTable(workspace, "floodZoneComparison")

# Add fields
arcpy.management.AddField(comparison_table, "FLD_ZONE", "TEXT", field_length=30)
arcpy.management.AddField(comparison_table, "Area_A_km2", "DOUBLE")
arcpy.management.AddField(comparison_table, "Area_B_km2", "DOUBLE")
arcpy.management.AddField(comparison_table, "Diff_km2", "DOUBLE")
arcpy.management.AddField(comparison_table, "Pct_A", "DOUBLE")
arcpy.management.AddField(comparison_table, "Pct_B", "DOUBLE")
arcpy.management.AddField(comparison_table, "Diff_Pct", "DOUBLE")

# Insert comparison results
with arcpy.da.InsertCursor(
    comparison_table,
    ["FLD_ZONE", "Area_A_km2", "Area_B_km2", "Diff_km2",
     "Pct_A", "Pct_B", "Diff_Pct"]
) as cursor:
    for zone in allZones:
        areaA, pctA = aAreas.get(zone, (0, 0))
        areaB, pctB = bAreas.get(zone, (0, 0))

        cursor.insertRow([
            zone,
            areaA,
            areaB,
            areaB - areaA,
            pctA,
            pctB,
            pctB - pctA
        ])

arcpy.AddMessage("Created the flood-zone comparison table.")
