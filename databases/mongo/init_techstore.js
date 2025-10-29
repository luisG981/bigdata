db = db.getSiblingDB('TechStoreDB');
db.productos.insertMany([
  {_id:1, nombre:"GPU RX 7600", categoria:"GPU", precio:6000, stock:15},
  {_id:2, nombre:"SSD NVMe 1TB", categoria:"Almacenamiento", precio:1400, stock:40},
  {_id:3, nombre:"Ryzen 7 5700G", categoria:"CPU", precio:3800, stock:10}
]);
