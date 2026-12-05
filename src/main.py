from machine import Pin, PWM, ADC, SoftI2C, RTC
import time
import network
import umail
import ssd1306
import dht

# === Config Wi-Fi et email ===
ssid = 'Wokwi-GUEST'
password = ''
sender_email = 'VOTRE_ADRESSE_GMAIL'
sender_name = 'ESP32'
sender_app_password = 'VOTRE_MOT_DE_PASSE_APPLICATION'
recipient_email = 'ADRESSE_DU_DESTINATAIRE'

# Sujets emails
email_subject_temp = 'ALERTE TEMPERATURE ELEVEE'
email_subject_temp_normal = 'TEMPÉRATURE RENTRÉE À LA NORMALE'
email_subject_gas = 'ALERTE NIVEAU DE GAZ ELEVÉ'
email_subject_gas_normal = 'NIVEAU DE GAZ RENTRÉ À LA NORMALE'
email_subject_absence = 'ALERTE ABSENCE PROLONGEE'
email_subject_absence_normal = 'ABSENCE TERMINÉE'
email_subject_history = 'HISTORIQUE CAPTEURS (1 MINUTE)'

# === OLED ===
i2c = SoftI2C(scl=Pin(22), sda=Pin(21))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

# === Capteurs ===
dht_sensor = dht.DHT22(Pin(4))
gas_pin = ADC(Pin(34))
gas_pin.atten(ADC.ATTN_11DB)
GAS_THRESHOLD = 4000

# === Capteur de mouvement PIR ===
pir_sensor = Pin(14, Pin.IN)
absence_timeout = 20  # secondes pour test
last_motion_time = time.time()

# === Buzzer et LED ===
buzzer = PWM(Pin(18))
buzzer.duty_u16(0)
led = Pin(5, Pin.OUT)
led.value(0)
# === Historique valeurs ===
history = []
# === Connexion Wi-Fi ===
def connect_wifi(ssid, password):
    station = network.WLAN(network.STA_IF)
    station.active(True)
    station.connect(ssid, password)
    print("Connexion Wi-Fi...")
    while not station.isconnected():
        print('.', end='')
        time.sleep(0.5)
    ip = station.ifconfig()[0]
    print("\nWi-Fi connecté:", station.ifconfig())
    return ip
# === Email ===
def send_email(subject, message):
    try:
        smtp = umail.SMTP('smtp.gmail.com', 587, ssl=False)
        smtp.login(sender_email, sender_app_password)
        smtp.to(recipient_email)
        smtp.write("From: {} <{}>\n".format(sender_name, sender_email))
        smtp.write("Subject: {}\n\n".format(subject))
        smtp.write(message)
        smtp.send()
        smtp.quit()
        print("Email envoyé:", subject)
    except Exception as e:
        print("Erreur envoi email:", e)
# === OLED ===
def oled_show(temp, hum, gas_level=None):
    oled.fill(0)
    oled.text("Temp: {:.1f} C".format(temp), 0, 0)
    oled.text("Hum: {:.1f} %".format(hum), 0, 20)
    if gas_level is not None:
        oled.text("Gaz: {}".format(gas_level), 0, 40)
    oled.show()

# === Détection de mouvement (24h/24) ===
def check_motion():
    return pir_sensor.value() == 1

# === Boucle principale ===
def main_loop():
    global last_motion_time
    connect_wifi(ssid, password)
    # Flags pour alertes répétées
    temp_alert_active = False
    gas_alert_active = False
    absence_alert_active = False
    temp, hum, gas_level, motion = 0, 0, 0, False
    last_history_time = time.time()
    last_email_temp = 0
    last_email_gas = 0
    last_email_absence = 0
    email_interval = 5  # secondes entre alertes répétées
    while True:
        timestamp = time.localtime()
        time_str = "{:02d}:{:02d}:{:02d}".format(timestamp[3], timestamp[4], timestamp[5])
        
        # --- Lecture capteurs ---
        try:
            dht_sensor.measure()
            temp = dht_sensor.temperature()
            hum = dht_sensor.humidity()
            gas_level = gas_pin.read()
            motion = check_motion()
            oled_show(temp, hum, gas_level)
            print(time_str, "Temp:", temp, "Hum:", hum, "Gaz:", gas_level, "Motion:", motion)
        except Exception as e:
            print("Erreur lecture capteurs:", e)
            oled.fill(0)
            oled.text("Erreur DHT22/Gaz", 0, 20)
            oled.show()

        # --- Historique avec timestamp ---
        history.append("[{}] Temp: {:.1f} C, Hum: {:.1f} %, Gaz: {}, Motion: {}".format(
            time_str, temp, hum, gas_level, "Détecté" if motion else "Aucun"))
        # --- Température ---
        if temp > 39:
            if not temp_alert_active or (time.time() - last_email_temp >= email_interval):
                send_email(email_subject_temp, "ALERTE: Température élevée: {:.1f} C".format(temp))
                temp_alert_active = True
                last_email_temp = time.time()
        elif temp_alert_active and temp <= 39:
            send_email(email_subject_temp_normal, "Température rentrée à la normale: {:.1f} C. Il est recommandé de visiter la personne.".format(temp))
            temp_alert_active = False

        # --- Gaz ---
        if gas_level > GAS_THRESHOLD:
            led.value(1)
            buzzer.freq(1000)
            buzzer.duty_u16(32768)
            if not gas_alert_active or (time.time() - last_email_gas >= email_interval):
                send_email(email_subject_gas, "Attention! Niveau de gaz élevé: {}".format(gas_level))
                gas_alert_active = True
                last_email_gas = time.time()
        elif gas_alert_active and gas_level <= GAS_THRESHOLD:
            send_email(email_subject_gas_normal, "Niveau de gaz rentré à la normale: {}. Il est recommandé de vérifier la pièce.".format(gas_level))
            led.value(0)
            buzzer.duty_u16(0)
            gas_alert_active = False

        # --- Absence ---
        if motion:
            last_motion_time = time.time()
        else:
            elapsed = time.time() - last_motion_time
            if elapsed > absence_timeout:
                if not absence_alert_active or (time.time() - last_email_absence >= email_interval):
                    send_email(email_subject_absence, "Absence prolongée détectée depuis {:.0f} minutes.".format(elapsed/60))
                    absence_alert_active = True
                    last_email_absence = time.time()
            elif absence_alert_active and elapsed <= absence_timeout:
                send_email(email_subject_absence_normal, "Mouvement détecté à nouveau. La personne est de retour. Il est recommandé de visiter la personne.")
                absence_alert_active = False

        # --- Envoi historique toutes les 60 secondes ---
        if time.time() - last_history_time >= 60:
            if history:
                message = "\n".join(history)
                send_email(email_subject_history, message)
                history.clear()
            last_history_time = time.time()

        time.sleep(2)

# === Lancer la boucle principale ===
main_loop()
