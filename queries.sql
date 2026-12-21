-- Q1: Which devices need repair?
SELECT * FROM devices WHERE status = 'Repair';

-- Q2: How many devices of each type?
SELECT device_type, COUNT(*) AS total FROM devices GROUP BY device_type;

-- Q3: Which devices are assigned to a person?
SELECT device_id, assigned_to FROM devices WHERE assigned_to NOT IN ('Lab A', 'Store');