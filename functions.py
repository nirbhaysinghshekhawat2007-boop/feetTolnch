def parse(feetInches):
    parts = feetInches.split(" ")
    feet = float(parts[0])
    inches = float(parts[1])
    return (feet, inches)

def convert(f, i):
    meters = f*0.3048 + i*0.0254
    return meters