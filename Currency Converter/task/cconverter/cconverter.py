import requests# write your code here!

def init_converter():
    my_currency = input().lower()
    if my_currency is None:
        return None

    return my_currency

def fetch_data(currency, target):
    output_data = dict()
    try:
        response = requests.get(f"http://www.floatrates.com/daily/{currency}.json")

        data = response.json()
        cap_target = target.upper()
        output_data[cap_target] = data[target]['rate']

    except requests.exceptions.RequestException as e:
        print(e)

    return output_data

def initial_fetch(cache, currency):
    try:
        response = requests.get(f"http://www.floatrates.com/daily/{currency}.json")
        data = response.json()

        if currency != 'usd' and currency != 'eur':
            initial_output = {'EUR': data['eur']['rate'], 'USD': data['usd']['rate']}
            cache.update(initial_output)
        if currency == 'usd':
            initial_output = {'EUR': data['eur']['rate']}
            cache.update(initial_output)
        if currency == 'eur':
            initial_output = {'USD': data['usd']['rate']}
            cache.update(initial_output)

    except requests.exceptions.RequestException as e:
        print(e)

    return cache

def main():
    my_currency = init_converter()
    cached_rates = {}
    initial_fetch(cached_rates, my_currency)
    while True:
        try:
            exchange_target = input().lower()
        except EOFError:
            break

        if not exchange_target:
            break
        try:
            amount_of_money = float(input())
        except (ValueError,EOFError):
            break

        print("Checking the cache...")
        if exchange_target.upper() in cached_rates:
            # do convertion
            print("Oh! It is in the cache!")
            cap_target = exchange_target.upper()
            rate = cached_rates[cap_target]
            convertion = rate * amount_of_money
            format_exchange_code = exchange_target.upper()
            print(f'You received {round(convertion, 2)} {format_exchange_code}.')
        else:
            print("Sorry, but it is not in the cache!")
            output = fetch_data(my_currency, exchange_target)
            cached_rates.update(output)
            cap_target = exchange_target.upper()
            rate = cached_rates[cap_target]
            convertion = rate * amount_of_money
            format_exchange_code = exchange_target.upper()
            print(f'You received {round(convertion, 2)} {format_exchange_code}.')


if __name__ == "__main__":
    main()
