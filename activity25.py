

#colors
#color_type


Sapphire= "Is a deep and captivating shade of blue inspired by the timeless beauty of the precious gemstone.\n " \
"Its rich and brilliant appearance reflects elegance, wisdom, and mystery, giving it a sense of luxury and sophistication.\n" \
" Much like the beauty of a midnight sky, it carries a quiet yet powerful presence that captures attention\n" \
" without being overwhelming. It symbolizes loyalty, confidence, and inner strength, \n" \
"making it a color that feels both majestic and enchanting."


Cobalt = "A vivid and striking shade of blue known for its strong and brilliant appearance.\n" \
"Its rich intensity gives it a bold personality that represents confidence, strength, and determination.\n" \
" Like the deep color of a clear ocean, it carries a sense of depth and elegance while standing out with \n" \
"its powerful and captivating presence."


Cerelean = "Is a bright and refreshing shade of blue with subtle green or " \
"cyan undertones.\nIt captures the natural beauty of a clear daytime sky and the peaceful " \
"appearance of shallow tropical waters.\n Its light and calming appearance creates a sense of freedom, " \
"freshness, and tranquility,\n making it a color that feels both uplifting and relaxing."


blue = [Cerelean, Cobalt, Sapphire] #level3
unique_colors = ["Amaranth", "Chartreuse", "Periwinkle", "Vermillion", blue, "Ochre"] #level2
color_pallete = ["Crimson", "Indigo", unique_colors, "Turquoise"]  #level1
color_type = {"unique":color_pallete,"new":"pastels","classic":"primary"}


print(color_type["unique"][2][4][2])

