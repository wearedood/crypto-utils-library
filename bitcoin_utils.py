"""
Bitcoin Utility Functions
A collection of utility functions for Bitcoin operations and blockchain interactions.
"""

import hashlib
import base58
import ecdsa
from typing import Optional, Tuple

class BitcoinUtils:
    """Utility class for Bitcoin operations."""
    
    @staticmethod
    def generate_private_key() -> str:
        """Generate a random private key for Bitcoin."""
        import secrets
        private_key = secrets.randbits(256)
        return hex(private_key)[2:].zfill(64)
    
    @staticmethod
    def private_key_to_public_key(private_key: str) -> str:
        """Convert private key to public key."""
        private_key_bytes = bytes.fromhex(private_key)
        signing_key = ecdsa.SigningKey.from_string(private_key_bytes, curve=ecdsa.SECP256k1)
        verifying_key = signing_key.get_verifying_key()
        public_key = b'\x04' + verifying_key.to_string()
        return public_key.hex()
    
    @staticmethod
    def public_key_to_address(public_key: str) -> str:
        """Convert public key to Bitcoin address."""
        public_key_bytes = bytes.fromhex(public_key)
        
        # SHA256 hash
        sha256_hash = hashlib.sha256(public_key_bytes).digest()
        
        # RIPEMD160 hash
        ripemd160_hash = hashlib.new('ripemd160', sha256_hash).digest()
        
        # Add version byte (0x00 for mainnet)
        versioned_payload = b'\x00' + ripemd160_hash
        
        # Double SHA256 for checksum
        checksum = hashlib.sha256(hashlib.sha256(versioned_payload).digest()).digest()[:4]
        
        # Combine and encode with Base58
        address_bytes = versioned_payload + checksum
        return base58.b58encode(address_bytes).decode('utf-8')
    
    @staticmethod
    def validate_address(address: str) -> bool:
        """Validate a Bitcoin address."""
        try:
            decoded = base58.b58decode(address)
            if len(decoded) != 25:
                return False
            
            payload = decoded[:-4]
            checksum = decoded[-4:]
            
            # Verify checksum
            hash_result = hashlib.sha256(hashlib.sha256(payload).digest()).digest()
            return hash_result[:4] == checksum
        except:
            return False
    
    @staticmethod
    def satoshi_to_btc(satoshi: int) -> float:
        """Convert satoshi to BTC."""
        return satoshi / 100_000_000
    
    @staticmethod
    def btc_to_satoshi(btc: float) -> int:
        """Convert BTC to satoshi."""
        return int(btc * 100_000_000)

# Example usage
if __name__ == "__main__":
    utils = BitcoinUtils()
    
    # Generate a new Bitcoin address
    private_key = utils.generate_private_key()
    public_key = utils.private_key_to_public_key(private_key)
    address = utils.public_key_to_address(public_key)
    
    print(f"Private Key: {private_key}")
    print(f"Public Key: {public_key}")
    print(f"Address: {address}")
    print(f"Address Valid: {utils.validate_address(address)}")
