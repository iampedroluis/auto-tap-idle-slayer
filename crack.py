# crack.py
import time
from drifact import DriverFactory


def speedrun(driver):
    try:
        # Detecta la app y activity actual
        current_package = driver.current_package
        current_activity = driver.current_activity
        print(f"App abierta: {current_package}")
        print(f"Activity actual: {current_activity}")

        size = driver.get_window_size()
        width = size['width']
        height = size['height']
        print(f"Tamaño pantalla: {width}x{height}")
        print("Iniciando taps infinitos en (500, 500). Presione Ctrl+C para detener.")

        last_second_tap = time.time()

        while True:
            # Cada 20 segundos hacer tap en el segundo botón
            if time.time() - last_second_tap >= 15:
                driver.tap([(903, 2165)], 130)
                print(f"Segundo botón presionado en {time.strftime('%H:%M:%S')}")
                last_second_tap = time.time()

    except KeyboardInterrupt:
        print("\n¡Bucle detenido por el usuario!")
    finally:
        DriverFactory.quit_driver()
        print("Driver cerrado correctamente.")

def saltos(driver):
    print("Seleccione el modo del segundo botón:")
    print("1 - velocidad")
    print("2 - sin velocidad")
    opcion = input("Ingrese 1 o 2: ").strip()

    if opcion == '1':
        modo = 'intervalado'
    elif opcion == '2':
        modo = 'unico'
    else:
        print("Opción inválida, se usará modo 'unico' por defecto.")
        modo = 'unico'

    try:
        # Detecta la app y activity actual
        current_package = driver.current_package
        current_activity = driver.current_activity
        print(f"App abierta: {current_package}")
        print(f"Activity actual: {current_activity}")

        size = driver.get_window_size()
        width = size['width']
        height = size['height']
        print(f"Tamaño pantalla: {width}x{height}")
        print("Iniciando taps infinitos en (500, 500). Presione Ctrl+C para detener.")

        last_second_tap = time.time()
        segundo_tap_realizado = False

        while True:
            # Tap constante en el primer botón
            for _ in range(5):  # 5 taps rápidos
                driver.tap([(500, 500)], 120)
                driver.tap([(500, 500)], 150)
                driver.tap([(500, 500)], 130)

            # Lógica del segundo tap
            if modo == 'intervalado':
                if time.time() - last_second_tap >= 60:
                    driver.tap([(885, 2124)], 130)
                    print(f"Segundo botón presionado en {time.strftime('%H:%M:%S')}")
                    last_second_tap = time.time()

            elif modo == 'unico' and not segundo_tap_realizado:
                driver.tap([(885, 2124)], 130)
                print(f"Segundo botón presionado (único) en {time.strftime('%H:%M:%S')}")
                segundo_tap_realizado = True

    except KeyboardInterrupt:
        print("\n¡Bucle detenido por el usuario!")
    finally:
        DriverFactory.quit_driver()
        print("Driver cerrado correctamente.")


def main():
    driver = DriverFactory.get_driver("capabilities.json")

    tipo = input("¿Qué tipo de tap quieres realizar? \n  1. SPEEDRUN  2. SKIPS \n  Ingrese 1 o 2  : ").strip()
    if tipo == '1':
        speedrun(driver)
    elif tipo == '2':
        saltos(driver)
    else:
        print("Opción inválida. Cerrando driver...")
        DriverFactory.quit_driver()


if __name__ == "__main__":
    main()
