import os
import sys
from config import DATA_DIR, MODEL_PATH
from anomaly_detector import anomaly_detector
from security.response import security_response
from utils.logger import logger
from sniffer import start_sniffing

def offline_mode():
    try:
        logger.info("Starting the anomaly detection system in OFFLINE mode...")

        logger.info("Training the model with sample data...")
        if not anomaly_detector.train():
            logger.error("Failed to train model. Exiting.")
            sys.exit(1)

        logger.info("Loading test data...")
        test_data = anomaly_detector.load_data()
        if test_data is None:
            logger.error("No test data available. Exiting.")
            sys.exit(1)

        logger.info("Analyzing network traffic for anomalies...")
        results = anomaly_detector.predict(test_data)
        if results is None:
            logger.error("Prediction failed. Exiting.")
            sys.exit(1)

        for idx in results['anomalies']:
            malicious_ip = f"192.168.1.{100 + idx}"
            try:
                security_response.block_ip(
                    malicious_ip,
                    reason=f"Anomaly detected in row {idx} with score {results['scores'][idx]:.2f}"
                )
                logger.info(f"Successfully processed threat from IP {malicious_ip}")
            except Exception as e:
                logger.error(f"Failed to process threat from IP {malicious_ip}: {str(e)}")

        total_anomalies = len(results['anomalies'])
        logger.info(f"Analysis complete. Found {total_anomalies} anomalies.")

        if total_anomalies > 0:
            logger.info("Blocked IPs:")
            for ip, info in security_response.get_blocked_ips().items():
                logger.info(f"- {ip} (Blocked at: {info['block_time']}, Reason: {info['reason']})")
        else:
            logger.info("No anomalies detected in this analysis.")

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        sys.exit(1)

def live_mode():
    logger.info("Starting the anomaly detection system in LIVE mode...")
    start_sniffing()

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "live":
        live_mode()
    else:
        offline_mode()
