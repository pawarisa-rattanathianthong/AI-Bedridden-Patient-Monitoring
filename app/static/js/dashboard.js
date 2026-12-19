let lastChartUpdate = 0;
let lastAlertSound = 0;
let alertSoundEnabled = false;
let audioContext = null;

const alertSoundInterval = 2000;
const chartTimestamps = [];

const postureClasses = {
    "Left Position": 0,
    "Reposition": 1,
    "Right Position": 2,
    "Supine Position": 3
};

const postureLabels = [
    "Left Position (0)",
    "Reposition (1)",
    "Right Position (2)",
    "Supine Position (3)"
];

const postureColors = [
    "#ef4444",
    "#f59e0b",
    "#3b82f6",
    "#22c55e"
];

const chartCanvas = document.getElementById("postureChart");

const postureChart = typeof Chart !== "undefined"
    ? new Chart(chartCanvas, {

        type: "line",

        data: {
            labels: [],
            datasets: [{
                label: "Patient Posture",
                data: [],
                borderColor: "#6366f1",
                backgroundColor: "#6366f1",
                borderWidth: 3,
                pointRadius: 4,
                stepped: true,
                tension: 0,

                segment: {
                    borderColor: context =>
                        postureColors[context.p1.parsed.y]
                        || "#9ca3af"
                }
            }]
        },

        options: {
            responsive: true,
            maintainAspectRatio: false,

            scales: {
                y: {
                    min: 0,
                    max: 3,
                    ticks: {
                        stepSize: 1,
                        callback: value => postureLabels[value]
                    }
                },

                x: {
                    title: {
                        display: true,
                        text: "Time"
                    }
                }
            }
        }

    }) : null;


/* Update real-time timeline */

function updatePostureChart(posture) {

    if (!postureChart) return;

    const now = Date.now();

    if (now - lastChartUpdate < 1000) return;

    lastChartUpdate = now;

    postureChart.data.labels.push(
        new Date(now).toLocaleTimeString("en-GB")
    );

    postureChart.data.datasets[0].data.push(
        postureClasses[posture] ?? null
    );

    chartTimestamps.push(now);

    while (
        chartTimestamps.length > 0 &&
        now - chartTimestamps[0] > 8000
    ) {

        chartTimestamps.shift();

        postureChart.data.labels.shift();

        postureChart.data.datasets[0].data.shift();
    }

    postureChart.update("none");
}


/* Demo alert sound */

function playBeep(startTime) {

    const oscillator = audioContext.createOscillator();

    const gainNode = audioContext.createGain();

    oscillator.type = "triangle";
    oscillator.frequency.value = 880;

    gainNode.gain.setValueAtTime(0.12, startTime);

    gainNode.gain.exponentialRampToValueAtTime(
        0.001, startTime + 0.25
    );

    oscillator.connect(gainNode);
    gainNode.connect(audioContext.destination);

    oscillator.start(startTime);
    oscillator.stop(startTime + 0.25);
}


function playAlertSound() {

    if (!alertSoundEnabled || !audioContext) return;

    if (audioContext.state !== "running") return;

    const now = audioContext.currentTime;

    playBeep(now);
    playBeep(now + 0.4);
}


const alertButton = document.getElementById(
    "alert-sound-button"
);

const alertSoundStatus = document.getElementById(
    "alert-sound-status"
);

alertButton.addEventListener("click", async () => {

    try {

        if (!alertSoundEnabled) {

            const AudioClass =
                window.AudioContext || window.webkitAudioContext;

            if (!AudioClass) return;

            if (!audioContext) {
                audioContext = new AudioClass();
            }

            await audioContext.resume();
        }

        alertSoundEnabled = !alertSoundEnabled;

        alertButton.textContent = alertSoundEnabled
            ? "Disable Alert Sound"
            : "Enable Alert Sound";

        alertSoundStatus.textContent = alertSoundEnabled
            ? "Alert sound is enabled"
            : "Alert sound is disabled";

    } catch (error) {

        console.error("Audio error:", error);
    }
});


/* Update dashboard from Flask API */

async function updatePosture() {

    try {

        const response = await fetch("/posture_status");

        if (!response.ok) {
            throw new Error("Cannot fetch posture status");
        }

        const data = await response.json();

        const detectionIndicator =
            document.getElementById("patient-detection-indicator");

        const detectionText =
            document.getElementById("patient-detection-text");

        detectionIndicator.className = data.patient_detected
            ? "detection-detected"
            : "detection-not-detected";

        detectionText.textContent = data.patient_detected
            ? "● Patient Detected"
            : "● Patient Not Detected";

        document.getElementById("current-posture").textContent =
            data.current_posture;

        document.getElementById("current-posture-text").textContent =
            data.current_posture;

        document.getElementById("posture-timer").textContent =
            `${data.posture_duration} seconds`;

        document.getElementById("reposition-count").textContent =
            data.reposition_count ?? 0;

        document.getElementById("last-posture-change").textContent =
            data.last_posture_change
                ? new Date(data.last_posture_change)
                    .toLocaleString("th-TH")
                : "No posture change yet";

        updatePostureChart(
            data.patient_detected ? data.current_posture : null
        );

        const alertElement =
            document.getElementById("alert-message");

        alertElement.textContent =
            data.alert_message || "No alerts";

        alertElement.classList.toggle(
            "alert-active",
            Boolean(data.alert_message)
        );

        if (data.alert_message && data.patient_detected) {

            const now = Date.now();

            if (now - lastAlertSound >= alertSoundInterval) {

                playAlertSound();
                lastAlertSound = now;
            }

        } else {

            lastAlertSound = 0;
        }

        const historyBody =
            document.getElementById("posture-history-body");

        historyBody.replaceChildren();

        const history = data.posture_history || [];

        if (history.length === 0) {

            const cell = historyBody.insertRow().insertCell();

            cell.colSpan = 3;
            cell.textContent = "No posture history yet";

        } else {

            history.forEach(record => {

                const row = historyBody.insertRow();

                row.insertCell().textContent = record.count;

                row.insertCell().textContent = record.posture;

                row.insertCell().textContent = record.time
                    ? new Date(record.time)
                        .toLocaleString("th-TH")
                    : "-";
            });
        }

    } catch (error) {

        console.error("Dashboard update error:", error);

        document.getElementById(
            "patient-detection-indicator"
        ).className = "detection-unknown";

        document.getElementById(
            "patient-detection-text"
        ).textContent = "Connection unavailable";

        document.getElementById(
            "alert-message"
        ).textContent = "Monitoring status unavailable";

    } finally {

        setTimeout(updatePosture, 500);
    }
}

updatePosture();
