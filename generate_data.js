const fs = require('fs');
const path = require('path');

// Create directory if not exists
const dir = path.join(__dirname, 'data');
if (!fs.existsSync(dir)){
    fs.mkdirSync(dir);
}

// Configuration
const NUM_ORDERS = 5000;
const STATES = ['Maharashtra', 'Madhya Pradesh', 'Uttar Pradesh', 'Delhi', 'Rajasthan', 'Gujarat', 'Karnataka', 'Tamil Nadu'];
const CATEGORIES = {
    'Clothing': ['T-shirt', 'Jeans', 'Shirt', 'Saree', 'Kurti'],
    'Electronics': ['Phone', 'Laptop', 'Printers', 'Accessories'],
    'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Sofas']
};
const PAYMENT_MODES = ['COD', 'UPI', 'Debit Card', 'Credit Card', 'EMI'];
const CUSTOMERS = ['Harivansh', 'Shiva', 'Madhav', 'Priyanka', 'Rahul', 'Anjali', 'Amit', 'Sneha'];

// Generate Orders Data
let csvContent = "Order_ID,Order_Date,Customer_Name,State,Category,Sub_Category,Payment_Mode,Amount,Profit,Quantity\n";
const startDate = new Date(2023, 0, 1); // Jan 1, 2023

let totalAmount = 0;
let totalProfit = 0;

for (let i = 0; i < NUM_ORDERS; i++) {
    const daysToAdd = Math.floor(Math.random() * 365);
    const orderDate = new Date(startDate);
    orderDate.setDate(orderDate.getDate() + daysToAdd);
    
    const categoryNames = Object.keys(CATEGORIES);
    const category = categoryNames[Math.floor(Math.random() * categoryNames.length)];
    const subCategories = CATEGORIES[category];
    const subCategory = subCategories[Math.floor(Math.random() * subCategories.length)];
    
    let amount = 0;
    let profitPct = 0;
    
    if (category === 'Electronics') {
        amount = Math.floor(Math.random() * (50000 - 5000 + 1)) + 5000;
        profitPct = Math.random() * (0.15 - 0.05) + 0.05;
    } else if (category === 'Furniture') {
        amount = Math.floor(Math.random() * (20000 - 2000 + 1)) + 2000;
        profitPct = Math.random() * (0.25 - 0.1) + 0.1;
    } else {
        amount = Math.floor(Math.random() * (5000 - 500 + 1)) + 500;
        profitPct = Math.random() * (0.4 - 0.15) + 0.15;
    }
    
    if (Math.random() < 0.1) {
        profitPct = -(Math.random() * (0.2 - 0.05) + 0.05);
    }
    
    const profit = parseFloat((amount * profitPct).toFixed(2));
    const quantity = Math.floor(Math.random() * 5) + 1;
    
    totalAmount += amount;
    totalProfit += profit;
    
    const formattedDate = orderDate.toISOString().split('T')[0];
    const customer = CUSTOMERS[Math.floor(Math.random() * CUSTOMERS.length)];
    const state = STATES[Math.floor(Math.random() * STATES.length)];
    const paymentMode = PAYMENT_MODES[Math.floor(Math.random() * PAYMENT_MODES.length)];
    
    csvContent += `OD${1000 + i},${formattedDate},${customer},${state},${category},${subCategory},${paymentMode},${amount},${profit},${quantity}\n`;
}

// Save to CSV
const filePath = path.join(dir, 'madhav_orders.csv');
fs.writeFileSync(filePath, csvContent);

console.log(`Successfully generated ${NUM_ORDERS} orders and saved to data/madhav_orders.csv`);
console.log(`Total Amount: ₹${totalAmount.toLocaleString()}`);
console.log(`Total Profit: ₹${totalProfit.toLocaleString()}`);
