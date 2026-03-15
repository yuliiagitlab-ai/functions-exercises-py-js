let stockMachine = {
    "Café": { prix: 1.5, quantite: 10 },
    "Soda": { prix: 2.0, quantite: 5 },
    "Barre-Bio": { prix: 2.5, quantite: 2 },
    "Eau": { prix: 1.0, quantite: 20 }
};

let creditUtilisateur = 0.0;

function remplirStock() {
    // On boucle sur chaque clé du dictionnaire
    for (let produit in stockMachine) {
        stockMachine[produit].quantite = 10;
    }
    console.log("%c[MAINTENANCE] Stock réinitialisé.", "color: orange; font-weight: bold;");
}

function afficherMenu() {
    console.log("\n--- PRODUITS DISPONIBLES ---");
    for (let produit in stockMachine) {
        let item = stockMachine[produit];
        let statut = item.quantite > 0 ? `${item.prix}€ (${item.quantite} restants)` : "[RUPTURE]";
        console.log(`${produit} : ${statut}`);
    }
}

function acheterProduit(nom) {
    let item = stockMachine[nom];

    if (!item) {
        console.error("Produit non trouvé.");
        return;
    }

    if (item.quantite > 0 && creditUtilisateur >= item.prix) {
        creditUtilisateur -= item.prix;
        item.quantite--;
        console.log(`✅ ${nom} délivré. Nouveau crédit : ${creditUtilisateur.toFixed(2)}€`);
    } else {
        console.warn("Achat impossible : stock ou crédit insuffisant.");
    }
}

// Pour tester le mode maintenance dans la console F12 :
// 1. Taper : afficherMenu()
// 2. Vider un stock : acheterProduit("Soda") jusqu'à rupture
// 3. Taper : let mdp = prompt("Code ?"); if(mdp === "1234") remplirStock();