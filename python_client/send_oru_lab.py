import socket

# Simulate an outpatient/inpatient lab result message (ORU^R01) sent from the hospital LIS (LIS_SYS)
# Test: Serum Glucose (Local code: GLU) | Result: 118 mg/dL (Abnormal Flag: H) | Status: Final (F)
oru_hl7 = (
    "MSH|^~\\&|LIS_SYS|NY_HOSPITAL|MIRTH_ENGINE|EHR_DB|20261124121500||ORU^R01|LABMSG001|P|2.5\r"
    "PID|1||MRN10086^^^NY_HOSPITAL^MR||DOE^JOHN^A||19850412|M\r"
    "OBR|1|ORD9001|ACC88001|2345-7^GLUCOSE^LN|||20261124113000\r"
    "OBX|1|NM|GLU^Serum Glucose^LOCAL||118|mg/dL|70-99|H|||F|||20261124114500\r"
)

# Wrap the HL7 payload with standard MLLP framing bytes (<SB> 0x0B ... <EB><CR> 0x1C 0x0D)
mllp_msg = b"\x0b" + oru_hl7.encode("utf-8") + b"\x1c\r"

# Transmit the lab observation message to Mirth Connect Channel 2 on TCP/MLLP port 6662
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(("127.0.0.1", 6662))
    s.sendall(mllp_msg)
    ack = s.recv(1024)
    print("Received Mirth Lab Channel ACK Response:\n", ack.decode("utf-8", errors="ignore"))
