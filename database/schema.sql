-- Initialize clinical EHR integration database
CREATE DATABASE IF NOT EXISTS hospital_ehr
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE hospital_ehr;

-- Constrained table for persisting normalized HL7 ORU^R01 lab observations
CREATE TABLE IF NOT EXISTS lab_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    message_control_id VARCHAR(50) NOT NULL UNIQUE COMMENT 'Maps to MSH-10 for end-to-end auditability and deduplication',
    patient_mrn VARCHAR(50) NOT NULL COMMENT 'Maps to PID-3 Patient Medical Record Number',
    patient_name VARCHAR(100) NOT NULL,
    accession_number VARCHAR(50) COMMENT 'Maps to OBR-3 Filler Order Number',
    loinc_code VARCHAR(20) NOT NULL COMMENT 'Standardized LOINC terminology code',
    test_name VARCHAR(100) NOT NULL,
    result_value VARCHAR(50) NOT NULL,
    units VARCHAR(20),
    reference_range VARCHAR(50),
    abnormal_flag VARCHAR(10) COMMENT 'Maps to OBX-8 (e.g., H, L, N)',
    observation_time VARCHAR(30) COMMENT 'Maps to OBX-14 Observation Date/Time',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_patient_mrn (patient_mrn),
    INDEX idx_loinc_code (loinc_code)
);
