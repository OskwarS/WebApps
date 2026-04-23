import ntplib
from time import ctime

def get_network_time(server_address="ntp.task.gda.pl"):
    try:
        ntp_client = ntplib.NTPClient()
        server_response = ntp_client.request(server_address, version=3)
        formatted_time = ctime(server_response.tx_time)
        print("Aktualny czas pobrany przez protokół NTP:")
        print(formatted_time)
    except Exception as error:
        print(f"Wystąpił problem podczas pobierania czasu: {error}")

if __name__ == "__main__":
    get_network_time()