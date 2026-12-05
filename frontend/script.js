// ======================================
// LOAD DASHBOARD DATA
// ======================================

async function loadDashboard() {

    try {

        const response = await fetch("http://127.0.0.1:5000/api/statistics");

        if (!response.ok) {
            throw new Error("Unable to fetch dashboard data");
        }

        const data = await response.json();

        // Display summary cards
        document.getElementById("totalCustomers").textContent =
            data.total_customers.toLocaleString();

        document.getElementById("averagePurchase").textContent =
            "$" + data.average_purchase;

        // Load category chart
        createCategoryChart(data.categories);

        // Load subscription chart
        createSubscriptionChart(data.subscriptions);

        // Load gender chart
        loadGenderChart();

        // Load seasonal chart
        loadSeasonChart();

    }

    catch (error) {

        console.error("Dashboard Error:", error);

        document.getElementById("totalCustomers").textContent = "Error";
        document.getElementById("averagePurchase").textContent = "Error";

    }

}


// ======================================
// CATEGORY CHART
// ======================================

function createCategoryChart(categories) {

    new Chart(document.getElementById("categoryChart"), {

        type: "bar",

        data: {
            labels: categories.map(item => item.category),

            datasets: [{
                label: "Number of Customers",
                data: categories.map(item => item.total),
                backgroundColor: [
                    "#2563eb",
                    "#16a34a",
                    "#f59e0b",
                    "#9333ea"
                ]
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: true
        }

    });

}


// ======================================
// SUBSCRIPTION CHART
// ======================================

function createSubscriptionChart(subscriptions) {

    new Chart(document.getElementById("subscriptionChart"), {

        type: "pie",

        data: {
            labels: subscriptions.map(item => item.subscription_status),

            datasets: [{
                data: subscriptions.map(item => item.total),
                backgroundColor: [
                    "#2563eb",
                    "#f59e0b"
                ]
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: true
        }

    });

}


// ======================================
// GENDER CHART
// ======================================

async function loadGenderChart() {

    const response = await fetch("http://127.0.0.1:5000/api/gender");

    const data = await response.json();

    new Chart(document.getElementById("genderChart"), {

        type: "doughnut",

        data: {
            labels: data.map(item => item.gender),

            datasets: [{
                data: data.map(item => item.total),
                backgroundColor: [
                    "#2563eb",
                    "#ec4899"
                ]
            }]
        }

    });

}


// ======================================
// SEASONAL CHART
// ======================================

async function loadSeasonChart() {

    const response = await fetch("http://127.0.0.1:5000/api/seasons");

    const data = await response.json();

    new Chart(document.getElementById("seasonChart"), {

        type: "bar",

        data: {
            labels: data.map(item => item.season),

            datasets: [{
                label: "Number of Customers",
                data: data.map(item => item.total),
                backgroundColor: [
                    "#16a34a",
                    "#f59e0b",
                    "#2563eb",
                    "#9333ea"
                ]
            }]
        }

    });

}


// ======================================
// START DASHBOARD
// ======================================

document.addEventListener("DOMContentLoaded", loadDashboard);