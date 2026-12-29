import requests
from abc import ABC, abstractmethod
import psycopg



class Payment_Gateway(ABC):

    @abstractmethod
    def initiate_payment(self):
        pass

    @abstractmethod
    def get_url(self):
        pass

    @abstractmethod
    def verify(self):
        pass



class Zibal_Gateway(Payment_Gateway):
    url = "https://gateway.zibal.ir/v1/request"
    __merchant = "zibal"
    __callback_url = "http://yourapiurl.com/callback.php"
    def __init__(self):
        self.amount = int(input("Please enter your desired amount:"))
        self.description = input("PLease write your description:")

    def initiate_payment(self):
        headers={"Content-Type": "application/json"}

        json = {
            "merchant": self.__merchant,
            "amount": self.amount,
            "callbackUrl": self.__callback_url,
            "description": self.description
        }
        try:   
            response = requests.post(self.url, json=json, headers=headers)
            data = response.json()
            response.raise_for_status()

            if data["result"] != 100 :
                return {
                    "success": False,
                    "status":data.get("result"),
                    "payment_id":None,
                    "message":data.get("message"),
                    "error":f"{data["message"]}, error code:{data.get("result")}",
                    "raw":data
                }
            
            return {
                "success":True ,
                "status":data.get("result"),
                "payment_id":data.get("trackId"),
                "message":data.get("message"),
                "error":None,
                "raw":data
                }
            
        except requests.exceptions.HTTPError as e:
            return {
                "success": False,
                "payment_id":None,
                "message":None,         
                "error":f"HTTPP {response.status_code}: {e}",
                "raw":None
                }
            
        except requests.exceptions.RequestException as e:
            #catches errors like timeouts, no internet, dns errors, etc.
            return {
                "success": False,
                "payment_id":None,
                "message":None,
                "error":f"Network error: {e}",
                "raw":None
                }

        except (ValueError, KeyError) as e:
            #catches invalid json or missing expected keys like "trackId"
            return {
                "success": False,
                "payment_id":None,
                "message":None,
                "error":f"Unexpected response format: {e}",
                "raw":None
                }


    def get_url(self, trackid):
        return f"https://gateway.zibal.ir/start/{trackid}"

    def verify(self, trackid):
        url1 = "https://gateway.zibal.ir/v1/verify"

        headers={
                "Content-Type": "application/json"
        }

        json = {
            "merchant" : self.__merchant,
            "trackId" : trackid
        }
        response = requests.post(url=url1, headers=headers, json=json)
        return response.json()




class Novino_Gateway(Payment_Gateway):
    url = "https://api.novinopay.com/payment/ipg/v2/request"
    __merchant_id = "test"
    __callback_url =  "http://yourapiurl.com/callback.php"

    def __init__(self):
        self.amount = int(input("Please enter your desired amount:"))
        self.description = input("PLease write your description:")

    def initiate_payment(self):
        headers={"Content-Type": "application/json"}

        json = {
            "merchant_id": self.__merchant_id,
            "amount": self.amount,
            "callback_url": self.__callback_url,
            "description": self.description
        }

        try:   
            response = requests.post(self.url, json=json, headers=headers)
            data = response.json()
            response.raise_for_status()

            if data["status"] != "100" :
                return {
                    "success": False,
                    "status":data.get("status"),
                    "payment_id":None,
                    "message":data.get("message"),
                    "error":f"{data["message"]}, error code:{data.get("status")}",
                    "raw":data
                }
            
            return {
                "success":True ,
                "status":data.get("status"),
                "payment_id":data.get("data").get("authority"),
                "message":data.get("message"),
                "error":None,
                "raw":data
                }
            
        except requests.exceptions.HTTPError as e:
            return {
                "success": False,
                "payment_id":None,
                "message":None,         
                "error":f"HTTPP {response.status_code}: {e}",
                "raw":None
                }
            
        except requests.exceptions.RequestException as e:
            #catches errors like timeouts, no internet, dns errors, etc.
            return {
                "success": False,
                "payment_id":None,
                "message":None,
                "error":f"Network error: {e}",
                "raw":None
                }

        except (ValueError, KeyError) as e:
            #catches invalid json or missing expected keys like "trackId"
            return {
                "success": False,
                "payment_id":None,
                "message":None,
                "error":f"Unexpected response format: {e}",
                "raw":None
                }

    def get_url(self, authority):
        return f"https://ipg.novinopay.com/StartPay/{authority}"
    
    def verify(self, authority):
        url1 = "https://api.novinopay.com/payment/ipg/v2/verification"

        headers={
                "Content-Type": "application/json"
        }

        json = {
            "merchant_id" : self.__merchant_id,
            "amount" : self.amount,
            "authority" : authority
        }

        response = requests.post(url1, json=json, headers=headers)
        return response.json()


class Zarinpal_Gateway(Payment_Gateway):
    url = "https://sandbox.zarinpal.com/pg/v4/payment/request.json"
    __merchant_id = "51e6c3f9-72bc-436d-ab32-7191a41f1339"
    __callback_url = "http://yourapiurl.com/callback.php"
    def __init__(self):
        self.amount = int(input("Please enter your desired amount:"))
        self.description = input("PLease write your description:")

    def initiate_payment(self):
        headers={"Content-Type": "application/json"}

        json = {
            "merchant_id": self.__merchant_id,
            "amount": self.amount,
            "callback_url": self.__callback_url,
            "description": self.description
        }

        try:   
            response = requests.post(self.url, json=json, headers=headers)
            data = response.json()
            response.raise_for_status()

            if data["data"]["code"] != 100 :
                return {
                    "success": False,
                    "status":data.get("data").get("code"),
                    "payment_id":None,
                    "message":data.get("data").get("message"),
                    "error":f"{data["message"]}, error code:{data.get("data").get("code")}",
                    "raw":data
                }
            
            return {
                "success":True ,
                "status":data.get("data").get("code"),
                "payment_id":data.get("data").get("authority"),
                "message":data.get("data").get("message"),
                "error":None,
                "raw":data.get("data")
                }
            
        except requests.exceptions.HTTPError as e:
            return {
                "success": False,
                "payment_id":None,
                "message":None,         
                "error":f"HTTPP {response.status_code}: {e}",
                "raw":None
                }
            
        except requests.exceptions.RequestException as e:
            #catches errors like timeouts, no internet, dns errors, etc.
            return {
                "success": False,
                "payment_id":None,
                "message":None,
                "error":f"Network error: {e}",
                "raw":None
                }

        except (ValueError, KeyError) as e:
            #catches invalid json or missing expected keys like "trackId"
            return {
                "success": False,
                "payment_id":None,
                "message":None,
                "error":f"Unexpected response format: {e}",
                "raw":None
                }

    def get_url(self, authority):
        return f"https://sandbox.zarinpal.com/pg/StartPay/{authority}"
    
    def verify(self, authority):
        url1 = "https://sandbox.zarinpal.com/pg/v4/payment/verify.json"

        headers={
                "Content-Type": "application/json"
        }

        json = {
            "merchant_id" : self.__merchant_id,
            "amount" : self.amount,
            "authority" : authority
        }

        response = requests.post(url1, json=json, headers=headers)
        return response.json()


def save_to_database(result, amount, description, gateway):
    data = {
        "payment_id":result.get("payment_id"),
        "gateway":gateway,
        "amount":amount,
        "status":result.get("status"),
        "success":True,
        "description":description
    }

    with psycopg.connect("dbname=payment-test user=postgres password=685Mnmo9@") as conn:
        with conn.cursor() as cur:
            cur.execute("""INSERT INTO payment(payment_id,gateway,amount,status,success,description) 
                            VALUES (%(payment_id)s, %(gateway)s, %(amount)s, %(status)s, %(success)s, %(description)s)""",
                        data)


def menu():
    print("Welcome ")
    print("""
    1)zibal
    2)novino
    3)zarinpal
    """)

answers = ["YES", "BALE", "OK", "AREH"]



if __name__ == "__main__":
    keep_testing = True

    while keep_testing:
        menu()
        gateways = {
            1 : Zibal_Gateway,
            2 : Novino_Gateway,
            3 : Zarinpal_Gateway
        }

        answer = int(input("Please choose one of the payment gateways that you want to test:"))
        if answer in gateways:
            client = gateways[answer]()
            
        else:
            print("You've entered a invalid answer")
            exit()

        initiation_result = client.initiate_payment()

        if not initiation_result["success"]:
            print("The payment has encountered an error")
            print(f"ERROR: {initiation_result["error"]}")
            exit()

        print("Payment initiated")

        save_to_database(initiation_result, client.amount, client.description, gateways[answer].__name__)
        payment_id = initiation_result["payment_id"]
        payment_url = client.get_url(payment_id)
        print(f"Payment url: {payment_url}")

        input("Please press enter to continue......")

        verification_result = client.verify(payment_id)
        print(verification_result)
        print()

        print("Do you want to try another time?")

        answer2 = input("Please enter your answer: ")
        if answer2.upper() in answers:
            keep_testing = True
            print()

        else:
            keep_testing = False
            print("Test ended")