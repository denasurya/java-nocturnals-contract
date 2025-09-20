onst { ethers } = require("hardhat");

// Pastikan alamat ini adalah alamat kontrak yang Anda deploy
const CONTRACT_ADDRESS = "0xa804894762c137aac8f7f33c27265bbb3dc485cd"; 
const TOTAL_NFTS = 10;

async function main() {
  const [owner] = await ethers.getSigners();
  console.log("Menghubungkan ke kontrak...");

  const javaNocturnals = await ethers.getContractAt("JavaNocturnals", CONTRACT_ADDRESS);

  console.log(`Mencetak ${TOTAL_NFTS} NFT ke alamat: ${owner.address}`);

  for (let i = 0; i < TOTAL_NFTS; i++) {
    console.log(`Mencetak NFT ${i + 1} dari ${TOTAL_NFTS}...`);
    const tx = await javaNocturnals.safeMint(owner.address);
    await tx.wait();
    console.log(`NFT #${i + 1} berhasil dicetak! Hash: ${tx.hash}`);
  }

  console.log(`\nSelamat! Semua ${TOTAL_NFTS} NFT telah berhasil dicetak.`);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});