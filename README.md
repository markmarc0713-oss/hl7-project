# Clinical HL7 v2 to FHIR R4 Integration Pipeline

An end-to-end healthcare interoperability pipeline built with **Mirth Connect (4.5.2)**, **MySQL 8.0**, and **Python 3**. This project simulates real-world clinical data workflows by ingesting, validating, normalizing, and routing HL7 v2.5 messages (`ADT^A01`, `ORU^R01`) over **TCP/MLLP**, persisting structured records to a relational database, and transforming lab observations into **HL7 FHIR R4** JSON resources via RESTful APIs.

---

## System Architecture

```mermaid
flowchart LR
    A["Python MLLP Client"] -->|"TCP/MLLP: ADT^A01"| B("Channel 1: Hospital_ADT_Receiver")
    B -->|"Valid PID-3"| C["Return MSA|AA"]
    B -->|"Missing PID-3 MRN"| D["Return MSA|AE Error"]

    A -->|"TCP/MLLP: ORU^R01"| E("Channel 2: Lab_ORU_Results_To_DB")
    E -->|"Dest 1: Parameterized SQL"| F[("MySQL 8.0 Audit DB")]
    E -->|"Dest 2: JS FHIR Transformer"| G["HAPI FHIR R4 Server /Observation"]

```

---

## Key Features & Clinical Safety Controls

* **TCP/MLLP Ingestion & ACK Handling (`Channel 1`):** Receives real-time `ADT^A01` admission feeds and enforces data integrity via JavaScript Source Filters. Automatically rejects malformed messages missing `PID-3` (MRN) with an `MSA|AE` negative acknowledgment to preserve a Single Source of Truth.
* **Terminology Normalization & SQL Injection Prevention (`Channel 2 - Dest 1`):** Maps local lab codes (`GLU`) to standardized **LOINC (`2345-7`)** concepts and persists clinical records into a constrained MySQL 8.0 database using parameterized queries (`\${var}`).
* **HL7 v2 to FHIR R4 Fan-Out Routing (`Channel 2 - Dest 2`):** Transforms pipe-delimited `ORU^R01` lab results into compliant **FHIR R4 `Observation`** JSON payloads (mapping `OBX-11` status, ISO-8601 `OBX-14` timestamps, and `MSH-10` control IDs for end-to-end audit trails) and transmits them via HTTP POST (`201 Created`).

---

## Proof of Execution

### 1. Fan-Out Routing & FHIR R4 `201 Created` Response
![Mirth FHIR 201 Created](screenshots/mirth_dashboard_201_created.png)

### 2. Clinical Validation & `MSA|AE` Negative Acknowledgment
![Mirth MSA AE Rejection](screenshots/mirth_msa_ae_rejection.png)

---

## Tech Stack
* **Interface Engine:** NextGen / Mirth Connect 4.5.2 (Docker)
* **Healthcare Standards:** HL7 v2.5 (`ADT^A01`, `ORU^R01`, `MSA`), HL7 FHIR R4 (`Observation`), LOINC, UCUM
* **Database:** MySQL 8.0
* **Languages:** JavaScript (Mirth Filters/Transformers), Python 3 (MLLP Test Client), SQL

---

## Quick Start
1. Start Mirth Connect 4.5.2 and MySQL 8.0 containers via Docker (`docker-compose up -d`).
2. Execute `database/schema.sql` to initialize the `hospital_ehr` database.
3. Import `channels/Hospital_ADT_Receiver.xml` and `channels/Lab_ORU_Results_To_DB.xml` into Mirth Connect, update DB credentials, and deploy channels.
4. Run the test scripts inside `python_client/` (`send_hl7.py`, `send_bad_hl7.py`, `send_oru_lab.py`) to test valid admissions/lab results and malformed message rejections.
