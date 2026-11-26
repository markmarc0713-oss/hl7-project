import socket

# Intentionally malformed ADT^A01 message: PID-3 (Patient MRN) is missing to test clinical validation & MSA|AE rejection
bad_hl7 = (
    "MSH|^~\\&|HIS_REG|NY_HOSPITAL|MIRTH_ENGINE|LAB_SYS|20261123204000||ADT^A01|MSG00002|P|2.5\r"
    "EVN|A01|20261123204000\r"
    "PID|1||||DOE^JOHN^A||19850412|M|||123 MAIN ST^^NEW YORK^NY^10001||555-0199\r"
    "PV1|1|I|ER^101^01||||1234^SMITH^JANE^^^DR\r"
)

# Wrap the raw HL7 payload with standard MLLP framing bytes (<SB> 0x0B ... <EB><CR> 0x1C 0x0D)
mllp_msg = b"\x0b" + bad_hl7.encode("utf-8") + b"\x1c\r"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(("127.0.0.1", 6661))
    s.sendall(mllp_msg)
    ack = s.recv(1024)
    print("Received Mirth ACK Response:\n", ack.decode("utf-8", errors="ignore"))
