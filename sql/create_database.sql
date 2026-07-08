DROP DATABASE IF EXISTS drugbank_db;

CREATE DATABASE IF NOT EXISTS drugbank_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE drugbank_db;
-- ==========================================================
-- BẢNG CHÍNH (PARENT TABLES)
-- ==========================================================
-- 2. Bảng lưu thông tin gốc của thuốc
CREATE TABLE drugs (
    drugbank_id VARCHAR(20) PRIMARY KEY, -- Ví dụ: DB00001
    name VARCHAR(255) NOT NULL,
    description TEXT,
    cas_number VARCHAR(20),
    unii VARCHAR(20),
    average_mass DECIMAL(12, 4),
    monoisotopic_mass DECIMAL(12, 4),
    state VARCHAR(50), -- solid, liquid, gas
    indication TEXT,
    pharmacodynamics TEXT,
    mechanism_of_action TEXT,
    toxicity TEXT,
    metabolism TEXT,
    absorption TEXT,
    half_life TEXT,
    protein_binding TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- 3. Bảng danh mục thuốc (Approved, Investigational, v.v.)
CREATE TABLE `groups`(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

-- 4. Bảng phân loại dược lý (Categories)
CREATE TABLE categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(255) UNIQUE NOT NULL,
    mesh_id VARCHAR(20)
);

-- 5. Bảng các mục tiêu sinh học (Targets, Enzymes, Transporters, Carriers)
CREATE TABLE partners (
    partner_id VARCHAR(20) PRIMARY KEY, -- ID từ file XML của DrugBank
    name VARCHAR(255),
    organism VARCHAR(255),
    uniprot_id VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ==========================================================
-- BẢNG CHI TIẾT (CHILD TABLES - Quan hệ 1-N)
-- ==========================================================

-- 6. Tên gọi khác của thuốc
CREATE TABLE drug_synonyms (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drug_id VARCHAR(20),
    synonym VARCHAR(255),
    language VARCHAR(50),
    coder VARCHAR(50),
    FOREIGN KEY (drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE
);

-- 7. Sản phẩm thương mại trên thị trường
CREATE TABLE drug_products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drug_id VARCHAR(20),
    name VARCHAR(255),
    labeller VARCHAR(255),
    ndc_id VARCHAR(50),
    dosage_form VARCHAR(255),
    strength VARCHAR(100),
    route VARCHAR(100),
    country VARCHAR(50),
    source VARCHAR(50),
    FOREIGN KEY (drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE
);

-- 8. Mã định danh ở các hệ thống khác (PubChem, ChEMBL...)
CREATE TABLE drug_external_identifiers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drug_id VARCHAR(20),
    resource VARCHAR(100), -- ví dụ: 'PubChem Compound'
    identifier VARCHAR(100),
    FOREIGN KEY (drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE
);

-- ==========================================================
-- BẢNG TRUNG GIAN (MAPPING TABLES - Quan hệ N-N)
-- ==========================================================

-- 9. Thuốc - Nhóm
CREATE TABLE drug_group_map (
    drug_id VARCHAR(20),
    group_id INT,
    PRIMARY KEY (drug_id, group_id),
    FOREIGN KEY (drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE,
    FOREIGN KEY (group_id) REFERENCES `groups`(id) ON DELETE CASCADE
);

-- 10. Thuốc - Danh mục dược lý
CREATE TABLE drug_category_map (
    drug_id VARCHAR(20),
    category_id INT,
    PRIMARY KEY (drug_id, category_id),
    FOREIGN KEY (drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(id) ON DELETE CASCADE
);

-- 11. Tương tác Thuốc - Thuốc
CREATE TABLE drug_interactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drug_id VARCHAR(20), -- Thuốc A
    interact_drug_id VARCHAR(20), -- Thuốc B
    description TEXT, -- Mô tả hậu quả tương tác
    FOREIGN KEY (drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE,
    FOREIGN KEY (interact_drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE
);

-- 12. Tương tác Thuốc - Mục tiêu (Quan trọng nhất)
CREATE TABLE drug_partner_interactions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    drug_id VARCHAR(20),
    partner_id VARCHAR(20),
    interaction_type ENUM('target', 'enzyme', 'transporter', 'carrier') NOT NULL,
    known_action VARCHAR(50), -- yes/no
    action TEXT, -- inhibitor, agonist...
    FOREIGN KEY (drug_id) REFERENCES drugs(drugbank_id) ON DELETE CASCADE,
    FOREIGN KEY (partner_id) REFERENCES partners(partner_id) ON DELETE CASCADE
);

-- ==========================================================
-- TẠO 2 BẢNG TẠM PHỤC VỤ CHUYỂN DỮ LIỆU TỪ FILE XML VÀO CSDL
-- ==========================================================

-- 13. Bảng tạm nhóm thuốc
CREATE TABLE tmp_groups (
    drug_id VARCHAR(20),
    group_name VARCHAR(50)
);

-- 14. Bảng tạm danh mục dược lý
CREATE TABLE tmp_categories (
    drug_id VARCHAR(20),
    category VARCHAR(255),
    mesh_id VARCHAR(20)
);

-- ==========================================================
-- TẠO INDEX ĐỂ TỐI ƯU TRUY VẤN
-- ==========================================================
CREATE INDEX idx_drug_name ON drugs(name);
CREATE INDEX idx_cas_number ON drugs(cas_number);
CREATE INDEX idx_unii ON drugs(unii); 
CREATE INDEX idx_synonym ON drug_synonyms(synonym);
CREATE INDEX idx_product ON drug_products(name);
CREATE INDEX idx_partner_name ON partners(name);
CREATE INDEX idx_interaction ON drug_interactions(drug_id);
CREATE INDEX idx_interact ON drug_interactions(interact_drug_id);
CREATE INDEX idx_external ON drug_external_identifiers(resource);
