Description of daily coding challenge number 133 (2025-12-21) from freeCodeCamp.org

# Daylight Hours
# December 21st is the winter solstice for the northern hemisphere and the summer
# solstice for the southern hemisphere. That means it's the day with the least daylight
# in the north and the most daylight in the south.
#
# Given a latitude number from -90 to 90, return a rough approximation of daylight hours
# on the solstice using the following table:
#
# |Latitude|Daylight Hours|
# |-|-|
# |-90|24|
# |-75|23|
# |-60|21|
# |-45|15|
# |-30|13|
# |-15|12|
# |0|12|
# |15|11|
# |30|10|
# |45|9|
# |60|6|
# |75|2|
# |90|0|
#
# - If the given latitude does not exactly match a table entry, use the value of the
#   closest latitude.
