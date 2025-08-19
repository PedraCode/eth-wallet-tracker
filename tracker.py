from web3 import Web3
import requests

# Free public Ethereum RPC (slow but works)
ETH_RPC = "https://rpc.ankr.com/eth"

w3 = Web3(Web3.HTTPProvider(ETH_RPC))

def get_balance(address):
    balance = w3.eth.get_balance(address)
    return w3.from_wei(balance, 'ether')

def get_transactions(address, count=10):
    # Using Etherscan public API for simplicity
    url = f"https://api.etherscan.io/api?module=account&action=txlist&address={address}&sort=desc&apikey=YourApiKeyToken"
    r = requests.get(url).json()
    if r.get("status") == "1":
        return r["result"][:count]
    return []

if __name__ == "__main__":
    address = input("Enter Ethereum wallet address: ").strip()
    if not w3.is_address(address):
        print("❌ Invalid address")
        exit()

    print(f"\n💰 Balance: {get_balance(address)} ETH\n")

    txs = get_transactions(address)
    print(f"📜 Last {len(txs)} transactions:")
    for tx in txs:
        print(f"- Hash: {tx['hash']} | From: {tx['from']} | To: {tx['to']} | Value: {w3.from_wei(int(tx['value']), 'ether')} ETH")
