import requests
from bs4 import BeautifulSoup

def check_http_headers(url):
    try:
        response = requests.get(url)
        headers = response.headers

        print(f"Análisis de encabezados HTTP para {url}")
        print("Encabezados HTTP:")
        for header, value in headers.items():
            print(f"{header}: {value}")

        # Ejemplos de análisis básico
        if 'X-Content-Type-Options' not in headers:
            print("¡Advertencia! Falta el encabezado X-Content-Type-Options.")
        if 'X-Frame-Options' not in headers:
            print("¡Advertencia! Falta el encabezado X-Frame-Options.")
        if 'Content-Security-Policy' not in headers:
            print("¡Advertencia! Falta el encabezado Content-Security-Policy.")

    except requests.RequestException as e:
        print(f"Error al acceder a {url}: {e}")

def check_common_vulnerabilities(url):
    # Aquí puedes agregar más comprobaciones de vulnerabilidades
    # Por ejemplo, buscar patrones comunes en URLs
    pass

def main():
    url = input("Introduce la URL del sitio web para analizar: ")
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url

    check_http_headers(url)
    check_common_vulnerabilities(url)

if __name__ == "__main__":
    main()
