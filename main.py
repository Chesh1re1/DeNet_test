from token_info import get_balance, get_balance_batch, get_token_info

user_address = "0x51f1774249Fc2B0C2603542Ac6184Ae1d048351d"
print(get_balance(user_address))

user_addresses = ['0x51f1774249Fc2B0C2603542Ac6184Ae1d048351d', '0x4830AF4aB9cd9E381602aE50f71AE481a7727f7C']
print(get_balance_batch(user_addresses))

token = "0x1a9b54a3075119f1546c52ca0940551a6ce5d2d0"
print(get_token_info(token))
