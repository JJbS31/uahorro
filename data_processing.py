
import matplotlib
matplotlib.use('Agg')
import requests
import pandas as pd
import matplotlib.pyplot as plt
import os

def generate_dashboard_data(start_date, end_date, unique_id):
    # ==========================================
    # 1. CONFIGURACIÓN Y PARAMETROS
    # ==========================================
    LAT = 25.6866
    LON = -100.3161
    URL = "https://climate-api.open-meteo.com/v1/climate"
    PARAMS = {
        "latitude": LAT,
        "longitude": LON,
        "start_date": start_date,
        "end_date": end_date,
        "models": "MRI_AGCM3_2_S",
        "daily": [
            "temperature_2m_mean",
            "temperature_2m_max",
            "relative_humidity_2m_mean",
            "shortwave_radiation_sum",
            "cloud_cover_mean",
            "wind_speed_10m_mean"
        ],
        "timezone": "America/Monterrey"
    }

    # ==========================================
    # 2. EXTRACCIÓN Y LIMPIEZA (ETL)
    # ==========================================
    print("Consultando API de Open-Meteo...")
    try:
        plt.close('all')
        response = requests.get(URL, params=PARAMS)
        response.raise_for_status()
        data = response.json()

        df = pd.DataFrame(data['daily'])
        df['time'] = pd.to_datetime(df['time'])
        nombres_claros = {
            'time': 'Fecha',
            'temperature_2m_mean': 'Temp_Promedio',
            'temperature_2m_max': 'Temp_Maxima',
            'relative_humidity_2m_mean': 'Humedad_Relativa',
            'shortwave_radiation_sum': 'Radiacion_Solar',
            'cloud_cover_mean': 'Nubosidad',
            'wind_speed_10m_mean': 'Velocidad_Viento'
        }
        df.rename(columns=nombres_claros, inplace=True)
        df.to_csv('monterrey_clima_2024.csv', index=False)
        print("✅ Datos descargados y guardados en 'monterrey_clima_2024.csv'")

        if not os.path.exists('static'):
            os.makedirs('static')

        # ==========================================
        # 3. VISUALIZACIÓN DE DATOS (EDA)
        # ==========================================
        plt.style.use('bmh')

        graph1_filename = f'grafica_temperatura_demanda_{unique_id}.png'
        graph1_path = os.path.join('static', graph1_filename)
        fig, ax1 = plt.subplots(figsize=(12, 6))
        color = 'tab:red'
        ax1.set_xlabel('Fecha')
        ax1.set_ylabel('Temperatura (°C)', color=color)
        ax1.plot(df['Fecha'], df['Temp_Maxima'], color=color, alpha=0.6, label='Temp Máxima Diaria')
        ax1.plot(df['Fecha'], df['Temp_Promedio'].rolling(7).mean(), color='darkred', linestyle='--', label='Tendencia Semanal')
        ax1.axhline(y=24, color='green', linestyle=':', linewidth=2, label='Umbral Confort (24°C)')
        ax1.legend(loc='upper left')
        ax1.set_title('Perfil Térmico Monterrey 2024: Predicción de Demanda de AC')
        plt.tight_layout()
        plt.savefig(graph1_path)
        print(f"✅ Gráfica de temperatura generada: {graph1_path}")

        graph2_filename = f'grafica_solar_vs_nubes_{unique_id}.png'
        graph2_path = os.path.join('static', graph2_filename)
        fig2, ax2 = plt.subplots(figsize=(12, 6))
        color_rad = 'tab:orange'
        ax2.set_xlabel('Fecha')
        ax2.set_ylabel('Radiación Solar (MJ/m²)', color=color_rad)
        ax2.plot(df['Fecha'], df['Radiacion_Solar'], color=color_rad, alpha=0.8, label='Energía Solar Disponible')
        ax2.tick_params(axis='y', labelcolor=color_rad)
        ax3 = ax2.twinx()
        color_cloud = 'tab:gray'
        ax3.set_ylabel('Nubosidad (%)', color=color_cloud)
        ax3.fill_between(df['Fecha'], df['Nubosidad'], color=color_cloud, alpha=0.2, label='Cobertura de Nubes')
        plt.title('Disponibilidad Energética: Solar vs Nubosidad')
        fig2.legend(loc='upper center', bbox_to_anchor=(0.5, 0.90), ncol=2)
        plt.tight_layout()
        plt.savefig(graph2_path)
        print(f"✅ Gráfica solar generada: {graph2_path}")
        
        plt.close('all')

        return (f'/static/{graph1_filename}', f'/static/{graph2_filename}')

    except Exception as e:
        print(f"❌ Error: {e}")
        plt.close('all')
        return None
