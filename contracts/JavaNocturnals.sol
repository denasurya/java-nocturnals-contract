// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "@openzeppelin/contracts/token/ERC721/ERC721.sol";
import "@openzeppelin/contracts/utils/Strings.sol"; // Alat bantu baru

contract JavaNocturnals is ERC721 {
    // Variabel untuk menghitung jumlah NFT yang sudah di-mint
    uint256 public s_tokenCounter;

    // Jumlah maksimal NFT yang bisa ada
    uint256 public constant MAX_SUPPLY = 10;

    constructor() ERC721("Java Nocturnals", "JVN") {
        s_tokenCounter = 0;
    }

    function safeMint(address to) public {
        // Cek apakah jumlah maksimal sudah tercapai
        require(s_tokenCounter < MAX_SUPPLY, "All NFTs have been minted");
        
        // Mint NFT baru ke alamat 'to' dengan ID token saat ini
        _safeMint(to, s_tokenCounter);

        // Naikkan penghitung token
        s_tokenCounter++;
    }

    // --- FUNGSI JEMBATAN (BARU) ---
    function tokenURI(uint256 tokenId) public pure override returns (string memory) {
        // Memastikan token yang diminta datanya itu benar-benar ada
        // require(_exists(tokenId), "URI query for nonexistent token");
        
        // Nanti kita akan ganti ini dengan link dari IPFS (fase selanjutnya).
        // Untuk sekarang, kita akan buat placeholder.
        string memory baseURI = "ipfs://bafybeie27wz2gu3cl2gnvkkgg32ztxlo3txlyp5h2vjbxaxb5tihbqcj2i/"; 
        
        // Menggabungkan alamat dasar dengan ID token.
        // Contoh: untuk tokenId #1, akan mengembalikan "ipfs://.../1.json"
        return string(abi.encodePacked(baseURI, Strings.toString(tokenId)));
    }
}