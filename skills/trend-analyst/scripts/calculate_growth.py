import sys

def main():
    try:
        # L'agent passera l'argument sous la forme "150, 215, 3"
        if len(sys.argv) < 2:
            print("Error: Missing arguments. Expected format: 'start, end, years'")
            return
            
        input_data = sys.argv[1]
        
        # Nettoyage et parsing
        parts =[float(x.strip()) for x in input_data.split(',')]
        if len(parts) != 3:
            print("Error: Need exactly 3 numbers separated by commas.")
            return
            
        start, end, years = parts[0], parts[1], parts[2]
        
        if years <= 0 or start == 0:
            print("Error: Invalid periods or zero start value.")
            return

        cagr = (end / start) ** (1 / years) - 1
        print(f"{cagr:.2%}") # C'est ce que l'agent lira
        
    except Exception as e:
        print(f"Calculation Script Error: {str(e)}")

if __name__ == "__main__":
    main()