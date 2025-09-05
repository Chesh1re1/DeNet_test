from erc20_abi import erc20_abi
from web3 import Web3

web3 = Web3(Web3.HTTPProvider("https://polygon-rpc.com/"))

def get_token_info(token_address):
    """
    Функция для получения информации по токену
    :param token_address: Адресс токена
    :return: Информация о токене в формате: Название, символ, количестов десятичных знаков, общее количество токенов
    """
    token_address = web3.to_checksum_address(token_address)
    # Создаем контракт
    token_contract = web3.eth.contract(address=token_address, abi=erc20_abi)

    try:
        # Получаем информацию о токене
        name = token_contract.functions.name().call()
        symbol = token_contract.functions.symbol().call()
        decimals = token_contract.functions.decimals().call()
        total_supply = token_contract.functions.totalSupply().call()

        # Форматируем общее количество токенов
        total_supply_formatted = total_supply / (10 ** decimals)
        return (f'Базовая информация о токене {token_address} :'
                f'\n    Название: {name};'
                f'\n    Символ: {symbol};'
                f'\n    Десятичные знаки: {decimals};'
                f'\n    Общее предложение: {total_supply_formatted:.2f}.')
    except Exception as e:
        print(f"Ошибка при получении информации: {e}")
        return None

def get_balance(user_address):
    """
    Функция для получения баланса токенов на указанном адресе
    :param user_address: адресс пользовательского кошелька
    :return: балансы токенов по указаным адресам
    """
    # Адрес контракта токена
    c_address = web3.to_checksum_address("0x1a9b54a3075119f1546c52ca0940551a6ce5d2d0")
    # Адрес пользователя, для которого хотим узнать баланс
    u_address = web3.to_checksum_address(user_address)
    # Инициализация контракта токена
    token_contract = web3.eth.contract(address=c_address, abi=erc20_abi)
    # Получаем баланс токенов на выбранном адресе
    balance = token_contract.functions.balanceOf(u_address).call()
    decimals = 18
    return f'{round(balance / (10 ** decimals), 2)} TBY или {balance}'

def get_balance_batch(list_addresses):
    """
    Функция для получения балансо токенов на указанных адресах
    :param list_addresses: список адрессов пользовательских кошельков
    :return: список балансов кошелька по каждому адресу
    """
    round_balances = []
    balances = []
    decimals = 18
    c_address = web3.to_checksum_address("0x1a9b54a3075119f1546c52ca0940551a6ce5d2d0")
    for i_token in range(len(list_addresses)):
        u_address = web3.to_checksum_address(list_addresses[i_token])
        token_contract = web3.eth.contract(address=c_address, abi=erc20_abi)
        balance = token_contract.functions.balanceOf(u_address).call()
        balances.append(balance)
        round_balances.append(round(balance / (10 ** decimals), 2))
    return f'{round_balances} или {balances}'
