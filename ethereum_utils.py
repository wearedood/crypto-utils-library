"""
Ethereum Utility Functions
A collection of utility functions for Ethereum operations and smart contract interactions.
"""

import hashlib
import rlp
from typing import Optional, Dict, Any
from eth_utils import keccak, to_checksum_address

class EthereumUtils:
    """Utility class for Ethereum operations."""
    
    @staticmethod
    def generate_private_key() -> str:
        """Generate a random private key for Ethereum."""
        import secrets
        private_key = secrets.randbits(256)
        return hex(private_key)[2:].zfill(64)
    
    @staticmethod
    def private_key_to_address(private_key: str) -> str:
        """Convert private key to Ethereum address."""
        from eth_keys import keys
        
        private_key_bytes = bytes.fromhex(private_key)
        private_key_obj = keys.PrivateKey(private_key_bytes)
        public_key = private_key_obj.public_key
        address = public_key.to_checksum_address()
        return address
    
    @staticmethod
    def validate_address(address: str) -> bool:
        """Validate an Ethereum address."""
        try:
            if not address.startswith('0x'):
                return False
            if len(address) != 42:
                return False
            int(address[2:], 16)  # Check if hex
            return True
        except ValueError:
            return False
    
    @staticmethod
    def wei_to_ether(wei: int) -> float:
        """Convert Wei to Ether."""
        return wei / 10**18
    
    @staticmethod
    def ether_to_wei(ether: float) -> int:
        """Convert Ether to Wei."""
        return int(ether * 10**18)
    
    @staticmethod
    def calculate_gas_cost(gas_used: int, gas_price_gwei: float) -> float:
        """Calculate transaction cost in ETH."""
        gas_price_wei = gas_price_gwei * 10**9
        total_cost_wei = gas_used * gas_price_wei
        return total_cost_wei / 10**18

# Example usage
if __name__ == "__main__":
    utils = EthereumUtils()
    
    # Generate a new Ethereum address
    private_key = utils.generate_private_key()
    
    print(f"Private Key: {private_key}")
    print(f"Address Valid: {utils.validate_address('0x742d35Cc6634C0532925a3b8D4C9db96C4b4d8b')}")
    
    # Convert between Wei and Ether
    wei_amount = 1000000000000000000  # 1 ETH in Wei
    ether_amount = utils.wei_to_ether(wei_amount)
    print(f"{wei_amount} Wei = {ether_amount} ETH")
