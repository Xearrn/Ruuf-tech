from typing import List, Tuple, Dict
import json


def calculate_panels(panel_width: int, panel_height: int, 
                    roof_width: int, roof_height: int) -> int:

    #Máximo número de paneles derechos que caben en una fila
    mspr = roof_width // panel_width
    max_panels = 0
    # Cuantas filas colocaré derechas
    for i in range((roof_height//panel_height)+ 1):
        #Paneles totales para i cantidad de filas derechas
        curr_panels = i*mspr

        #Espacio restante
        rem_space_side = roof_width - mspr*panel_width
        rem_space_down = roof_height - i*panel_height
        
        #Llenamos con rotados
        side_fill = (rem_space_side // panel_height) * ((i * panel_height) // panel_width)
        down_fill = (rem_space_down // panel_width) * (roof_width // panel_height)

        total_panels = curr_panels + side_fill + down_fill
        
        max_panels = max(max_panels, total_panels)
    
    #Ahora partimos con los rectangulos rotados y rellenamos con derechos

    #Máximo número de paneles derechos que caben en una fila
    mlpr = roof_width // panel_height
    max_panels_rotated = 0

    for i in range((roof_height // panel_width) + 1):
        #Paneles totales para i cantidad de filas rotadas
        curr_rot_panels = mlpr*i

        #Espacio restante
        rem_space_side = roof_width - mlpr * panel_height
        rem_space_down = roof_height - i * panel_width

        #Llenamos con derechos

        side_fill = (rem_space_side // panel_width) *((i*panel_width) // panel_height)
        down_fill = (rem_space_down // panel_height) * (roof_width // panel_width)

        total_panels = curr_rot_panels + side_fill + down_fill

        max_panels_rotated = max(max_panels_rotated, total_panels)
    
    return max(max_panels, max_panels_rotated)
        

def run_tests() -> None:
    with open('test_cases.json', 'r') as f:
        data = json.load(f)
        test_cases: List[Dict[str, int]] = [
            {
                "panel_w": test["panelW"],
                "panel_h": test["panelH"],
                "roof_w": test["roofW"],
                "roof_h": test["roofH"],
                "expected": test["expected"]
            }
            for test in data["testCases"]
        ]
    
    print("Corriendo tests:")
    print("-------------------")
    
    for i, test in enumerate(test_cases, 1):
        result = calculate_panels(
            test["panel_w"], test["panel_h"], 
            test["roof_w"], test["roof_h"]
        )
        passed = result == test["expected"]
        
        print(f"Test {i}:")
        print(f"  Panels: {test['panel_w']}x{test['panel_h']}, "
              f"Roof: {test['roof_w']}x{test['roof_h']}")
        print(f"  Expected: {test['expected']}, Got: {result}")
        print(f"  Status: {'✅ PASSED' if passed else '❌ FAILED'}\n")


def main() -> None:
    print("🐕 Wuuf wuuf wuuf 🐕")
    print("================================\n")
    
    run_tests()


if __name__ == "__main__":
    main()
