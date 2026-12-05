"""
Section 06: Cisco EDM Webhook Handler Server

TODO: Create webhook endpoints that receive and process alerts from Cisco EDM applets!
This server completes the event-driven automation loop.

Hint: EDM applets send JSON data - make sure your endpoints can handle the expected formats!
"""

# TODO: Import required modules for webhook handling
# Hint: from fastapi import FastAPI, Request
# TODO: Import any other modules (datetime, logging, etc.)
from fastapi import FastAPI, Request
import datetime
import logging

logging.basicConfig(filename="edm_webhook_server.log", level=logging.INFO)
# TODO: Create your FastAPI application for EDM webhook handling
# Hint: Add a title about EDM webhook processing
app = FastAPI(title="EDM Webhook Processing Server")

# TODO: Create a basic test webhook endpoint for EDM testing
# Hint: @app.post("/test-webhook")
@app.post("/test-webhook")
def handle_test_webhook(webhook_data: dict):
    """
    TODO: Handle test webhooks from EDM applets
    
    This endpoint receives manual test triggers from your EDM_WEBHOOK_TEST applet.
    Use this to verify your EDM-to-webhook communication is working.
    """
    
    # TODO: Process the test webhook data
    try:
        logging.info(f"Received test webhook data")
        logging.info(f"Webhook data: {webhook_data}")
        logging.info(f"Processing test webhook completed successfully")
        return {
        "webhook_handler": "EDM Test Webhook Received",
        "received_data": webhook_data, 
        "device_source": webhook_data.get("device", "unknown"),
        "event_type": "test_event",
        "status": "success",
        "message": "EDM webhook communication verified! 🎉"
        }

    except Exception as e:
        logging.error(f"Error processing test webhook: {e}")
        return {
            "webhook_handler": "EDM Test Webhook Received",
            "status": "failure",
            "message": f"Error processing webhook: {e}"
        }


# TODO: Create interface alert webhook handler
# Hint: @app.post("/interface-alert")
@app.post("/interface-alert")
def handle_interface_alert(interface_data: dict):
    """
    TODO: Handle interface status change alerts from EDM
    
    Expected data from INTERFACE_STATUS_WEBHOOK applet:
    {
        "event_type": "interface_change",
        "device": "device-name",
        "interface": "GigabitEthernet0/0/1", 
        "timestamp": "event-timestamp",
        "raw_message": "syslog-message"
    }
    
    Process the interface change and take appropriate action!
    """
    
    # TODO: Extract interface information
    device_name = interface_data.get("device", "unknown")
    interface_name = interface_data.get("interface", "unknown")
    event_timestamp = interface_data.get("timestamp", "unknown")
    logging.info(f"Received interface alert for device: {device_name}, interface: {interface_name}, timestamp: {event_timestamp}")
    # TODO: Determine interface status from raw message
    raw_message = interface_data.get("raw_message", "")
    if "down" in raw_message.lower():
        interface_status = "DOWN"
        severity = "HIGH"
        action_needed = "Investigate interface failure immediately"
    elif "up" in raw_message.lower():
        interface_status = "UP" 
        severity = "INFO"
        action_needed = "Interface recovery - monitor for stability"
    else:
        interface_status = "UNKNOWN"
        severity = "MEDIUM"
        action_needed = "Review interface status"

    logging.info(f"Interface status determined: {interface_status}, severity: {severity}, action needed: {action_needed}")
    # TODO: Return processed alert information
    logging.info(f"Returning processed interface alert for device: {device_name}, interface: {interface_name}")
    return {
        "webhook_handler": "Interface Alert Processed",
        "device": device_name,
        "interface": interface_name,
        "status": interface_status,
        "severity": severity,
        "timestamp": event_timestamp,
        "recommended_action": action_needed,
        "alert_processed": True,
        "next_steps": "Alert logged and team notified"
    }


# TODO: Create CPU alert webhook handler 
# Hint: @app.post("/cpu-alert")
@app.post("/cpu-alert")
def handle_cpu_alert(cpu_data: dict):
    """
    TODO: Handle high CPU utilization alerts from EDM
    
    Expected data from CPU_HIGH_WEBHOOK applet:
    {
        "event_type": "high_cpu",
        "device": "device-name",
        "cpu_percent": "85",
        "timestamp": "event-timestamp", 
        "threshold": "80"
    }
    """
    
    # TODO: Extract CPU information
    device_name = cpu_data.get("device", "unknown")
    cpu_percent = cpu_data.get("cpu_percent", "0")
    threshold = cpu_data.get("threshold", "80")
    logging.info(f"Received CPU alert for device: {device_name}, CPU utilization: {cpu_percent}%")
    # TODO: Determine severity based on CPU level
    cpu_value = float(cpu_percent) if cpu_percent else 0

    logging.info(f"Determining severity for CPU utilization: {cpu_value}%")
    if cpu_value >= 95:
        severity = "CRITICAL" 
        action = "Immediate investigation required - potential service impact"
    elif cpu_value >= 85:
        severity = "HIGH"
        action = "Schedule maintenance window to investigate CPU usage"
    else:
        severity = "MEDIUM"
        action = "Monitor CPU trends - consider preventive maintenance"
    logging.info(f"CPU alert processed for device: {device_name}, severity: {severity}, recommended action: {action}")
    return {
        "webhook_handler": "CPU Alert Processed",
        "device": device_name,
        "cpu_utilization": f"{cpu_percent}%",
        "threshold_exceeded": f"{threshold}%",
        "severity": severity,
        "recommended_action": action,
        "alert_id": f"CPU-{device_name}-{cpu_percent}",
        "status": "processed"
    }


# TODO: Create memory alert webhook handler
# Hint: @app.post("/memory-alert") 
@app.post("/memory-alert")
def handle_memory_alert(memory_data: dict):
    """
    TODO: Handle low memory alerts from EDM
    
    Expected data from MEMORY_WARNING_WEBHOOK applet:
    {
        "event_type": "low_memory",
        "device": "device-name",
        "memory_free_percent": "15",
        "timestamp": "event-timestamp"
    }
    """
    
    # TODO: Process memory alert data
    device_name = memory_data.get("device", "unknown")
    memory_free = memory_data.get("memory_free_percent", "unknown")
    logging.info(f"Received memory alert for device: {device_name}, memory free: {memory_free}%")
    
    # TODO: Determine appropriate response
    logging.info(f"Determining response for memory alert on device: {device_name}, memory free: {memory_free}%")
    return {
        "webhook_handler": "Memory Alert Processed", 
        "device": device_name,
        "memory_free": f"{memory_free}%",
        "status": "low_memory_detected",
        "recommended_action": "Review memory-intensive processes and consider cleanup",
        "alert_processed": True
    }


# TODO: Create configuration change webhook handler
# Hint: @app.post("/config-change")
@app.post("/config-change")
def handle_config_change(config_data: dict):
    """
    TODO: Handle configuration change notifications from EDM
    
    Log configuration changes for audit and compliance purposes.
    """
    
    # TODO: Extract configuration change information
    device_name = config_data.get("device", "unknown")
    change_timestamp = config_data.get("timestamp", "unknown")
    syslog_message = config_data.get("syslog_message", "")

    logging.info(f"Received configuration change for device: {device_name}, timestamp: {change_timestamp}")
    return {
        "webhook_handler": "Configuration Change Logged",
        "device": device_name,
        "change_time": change_timestamp,
        "change_details": syslog_message,
        "compliance_logged": True,
        "audit_trail": "Configuration change recorded for compliance review"
    }


# TODO: Create error pattern webhook handler
# Hint: @app.post("/error-alert")
@app.post("/error-alert")
def handle_error_alert(error_data: dict):
    """
    TODO: Handle critical error pattern alerts from EDM
    
    Process error/critical/alert syslog messages caught by EDM pattern matching.
    """
    
    # TODO: Process error alert
    device_name = error_data.get("device", "unknown")
    error_message = error_data.get("error_message", "")
    error_timestamp = error_data.get("timestamp", "")

    logging.info(f"Received error alert for device: {device_name}, error message: {error_message}, timestamp: {error_timestamp}")
    return {
        "webhook_handler": "Error Alert Processed",
        "device": device_name,
        "error_detected": error_message,
        "timestamp": error_timestamp,
        "severity": "HIGH",
        "action_taken": "Error logged and escalated to operations team",
        "ticket_created": "AUTO-ERROR-" + device_name + "-" + error_timestamp[:10]
    }


# TODO: Create business hours alert handler
# Hint: @app.post("/business-alert")
@app.post("/business-alert")
def handle_business_hours_alert(business_data: dict):
    """
    TODO: Handle alerts that only trigger during business hours
    
    These are high-priority alerts that need immediate attention during work hours.
    """
    
    # TODO: Process business hours alert
    device_name = business_data.get("device", "unknown")
    alert_hour = business_data.get("hour", "unknown")
    logging.info(f"Received business hours alert for device: {device_name}, alert hour: {alert_hour}")
    
    return {
        "webhook_handler": "Business Hours Alert",
        "device": device_name, 
        "alert_time": f"{alert_hour}:xx (business hours)",
        "priority": "IMMEDIATE",
        "escalation": "Alert sent to on-call engineer",
        "business_impact": "Potential impact during business hours - immediate response required"
    }


# TODO: Create health check webhook handler
# Hint: @app.post("/health-check")
@app.post("/health-check")
def handle_health_check(health_data: dict):
    """
    TODO: Handle periodic health check webhooks from EDM
    
    Process regular health status reports from devices.
    """
    
    # TODO: Process health check data
    device_name = health_data.get("device", "unknown")
    check_timestamp = health_data.get("timestamp", "")
    logging.info(f"Received health check for device: {device_name}, timestamp: {check_timestamp}")
    
    return {
        "webhook_handler": "Health Check Received",
        "device": device_name,
        "check_time": check_timestamp,
        "health_status": "received",
        "monitoring": "Device health data logged for trend analysis",
        "next_check": "Scheduled automatically by EDM applet"
    }


# TODO: Create a comprehensive webhook status endpoint
# Hint: @app.get("/webhook-status")
@app.get("/webhook-status")
def get_webhook_status():
    """
    TODO: Provide status of your webhook handling system
    
    Show which EDM webhook endpoints are available and their purposes.
    """
    
    webhook_endpoints = {
        "test-webhook": "Manual EDM applet testing", 
        "interface-alert": "Interface status change notifications",
        "cpu-alert": "High CPU utilization alerts", 
        "memory-alert": "Low memory warnings",
        "config-change": "Configuration change audit logging",
        "error-alert": "Critical error pattern detection",
        "business-alert": "Business hours priority alerts",
        "health-check": "Periodic device health monitoring",
        "webhook-status": "Comprehensive status of webhook handling system",
        "count-webhooks": "Count of received webhooks by type"
    }
    
    return {
        "webhook_server": "EDM Alert Handler",
        "status": "operational", 
        "available_endpoints": webhook_endpoints,
        "total_endpoints": len(webhook_endpoints),
        "edm_integration": "Ready to receive Cisco EDM applet webhooks",
        "documentation": "See edm_configurations.md for applet configurations"
    }


# TODO (Optional): Add logging and monitoring for webhook activities
# Ideas:
# - Log all incoming webhooks to a file
# - Count webhook types received 
# - Track device activity patterns
# - Store webhook history for analysis
@app.get("/count-webhooks")
def count_webhooks():
    """
    TODO: Provide a count of received webhooks by type
    """
    # Placeholder implementation
    webhook_counts = {
        "test-webhook": 0,
        "interface-alert": 0,
        "cpu-alert": 0,
        "memory-alert": 0,
        "config-change": 0,
        "error-alert": 0,
        "business-alert": 0,
        "health-check": 0,
        "webhook-status": 0,
        "count-webhooks": 0
    }

    # I will add one to each webhook to show how many times a webhook has been received
    for webhook_type in webhook_counts:
        webhook_counts[webhook_type] += 1

    return webhook_counts


if __name__ == "__main__":
    print("⚡ Cisco EDM Webhook Handler Server")
    print("=" * 50)
    print("To run this server:")
    print("1. Complete all TODO items above") 
    print("2. Run: uvicorn edm_webhook_server:app --reload --host 0.0.0.0 --port 8000")
    print("3. Configure EDM applets to point to this server")
    print("4. Visit: http://localhost:8000/docs")
    print()
    print("EDM Webhook Endpoints:")
    print("  POST /test-webhook      - EDM applet testing")
    print("  POST /interface-alert   - Interface status changes")
    print("  POST /cpu-alert        - CPU utilization alerts") 
    print("  POST /memory-alert     - Memory warnings")
    print("  POST /config-change    - Configuration change logs")
    print("  POST /error-alert      - Error pattern alerts")
    print("  POST /business-alert   - Business hours alerts")
    print("  POST /health-check     - Periodic health monitoring")
    print("  GET  /webhook-status   - Webhook system status")
    print()
    print("📋 Next Steps:")
    print("1. Deploy EDM applets from edm_configurations.md")
    print("2. Update webhook URLs in applet configurations") 
    print("3. Test with: event manager run WEBHOOK_TEST")
    print("4. Monitor webhook activity in server logs")
    print()
    print("🎉 Complete Event-Driven Automation Ready!")
