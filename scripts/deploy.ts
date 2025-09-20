const { ethers } = require("hardhat");

async function main() {
  console.log("Deploying contract...");
  const contractFactory = await ethers.getContractFactory("JavaNocturnals");
  const contract = await contractFactory.deploy();

  // MENUNGGU DEPLOYMENT SELESAI (SINTAKSIS BARU)
  await contract.waitForDeployment();

  // MENDAPATKAN ALAMAT KONTRAK (SINTAKSIS BARU)
  const contractAddress = await contract.getAddress();
  console.log(`Contract deployed to address: ${contractAddress}`);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});