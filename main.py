import requests
from abc import ABC, abstractmethod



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

            if data["result"] != "100" :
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

            if data["code"] != "100" :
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


def menu():
    print("Welcome ")
    print("""
    1)zibal
    2)novino
    3)zarinpal
    """)





if __name__ == "__main__":
    menu()
    answer = int(input("Please choose one of the payment gateways that you want to test:"))

    if answer == 1:
        client = Zibal_Gateway()
        initiation_result = client.initiate_payment()
        print("payment initiated")

        trackid = initiation_result["payment_id"]
        payment_tab = client.get_url(trackid)
        print(payment_tab)
        input("Please press enter to continue .....")

        verification_result = client.verify(trackid)
        print(verification_result)

    elif answer == 2:
        client = Novino_Gateway()
        initiation_result = client.initiate_payment()
        print("payment initiated")

        authority = initiation_result["payment_id"]
        payment_tab = client.get_url(authority)
        print(payment_tab)
        input("Please press enter to continue .....")

        verification_result = client.verify(authority)
        print(verification_result)

    elif answer == 3:
        client = Zarinpal_Gateway()
        initiation_result = client.initiate_payment()
        print("payment initiated")

        authority = initiation_result["payment_id"]
        payment_tab = client.get_url(authority)
        print(payment_tab)
        input("Please press enter to continue .....")

        verification_result = client.verify(authority)
        print(verification_result)

    
    else:
        print("please choose a number in the menu")
