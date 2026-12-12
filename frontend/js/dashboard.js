
// =====================================
// 1. DISPLAY CURRENT DATE
// =====================================

const dateElement = document.getElementById("currentDate");

if (dateElement) {
    dateElement.textContent = new Date().toLocaleDateString("en-IN", {
        day: "numeric",
        month: "short",
        year: "numeric"
    });
}


// =====================================
// 2. PROJECT PROGRESS DOUGHNUT CHART
// =====================================

const projectCanvas = document.getElementById("projectChart");

if (projectCanvas && typeof Chart !== "undefined") {

    const completed = Number(projectCanvas.dataset.completed || 0);
    const inProgress = Number(projectCanvas.dataset.progress || 0);
    const pending = Number(projectCanvas.dataset.pending || 0);

    new Chart(projectCanvas, {
        type: "doughnut",

        data: {
            labels: ["Completed", "In Progress", "Pending"],

            datasets: [{
                data: [completed, inProgress, pending],

                backgroundColor: [
                    "#28a745",
                    "#2876ed",
                    "#ffc107"
                ],

                borderWidth: 2,
                hoverOffset: 8
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            plugins: {
                legend: {
                    position: "bottom"
                },

                tooltip: {
                    enabled: true
                }
            }
        }
    });
}


// =====================================
// 3. TEAM PERFORMANCE CHART
// =====================================


// =====================================
// TEAM PERFORMANCE DYNAMIC CHART
// =====================================

const teamCanvas = document.getElementById("teamChart");
const teamDataElement = document.getElementById("team-chart-data");

if (
    teamCanvas &&
    teamDataElement &&
    typeof Chart !== "undefined"
) {

    const teamData = JSON.parse(teamDataElement.textContent);

    new Chart(teamCanvas, {
        type: "bar",

        data: {
            labels: teamData.labels,

            datasets: [
                {
                    label: "Total Assigned",
                    data: teamData.total,
                    backgroundColor: "#2876ed"
                },
                {
                    label: "Completed",
                    data: teamData.completed,
                    backgroundColor: "#28a745"
                },
                {
                    label: "Pending",
                    data: teamData.pending,
                    backgroundColor: "#ffc107"
                }
            ]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        precision: 0
                    }
                }
            },

            plugins: {
                legend: {
                    position: "bottom"
                }
            }
        }
    });
}
