USE KOMTER

CREATE TABLE Mahasiswa(
	NIM NVARCHAR(10) PRIMARY KEY,
	Nama NVARCHAR(100),
	Alamat NVARCHAR(100)
);

CREATE TABLE DOSEN(
	NIP NVARCHAR(10) PRIMARY KEY,
	Nama NVARCHAR(100),
	Alamat NVARCHAR(100) 
);

CREATE TABLE MATKUL(
	KodeMK NVARCHAR(5) PRIMARY KEY,
	NamaMK NVARCHAR(50),
	SKS INT,
	Semester INT
);

CREATE TABLE KULIAH(
	ID INT PRIMARY KEY IDENTITY(1,1),
	NIM NVARCHAR(10),
	NIP NVARCHAR(10),
	KodeMK NVARCHAR(5),
	Nilai DECIMAL(3,2)
);


INSERT INTO Mahasiswa (NIM, Nama, Alamat) VALUES
('M001', 'Andi Saputra', 'Solo'),
('M002', 'Budi Santoso', 'Yogyakarta'),
('M003', 'Citra Dewi', 'Semarang'),
('M004', 'Dewi Lestari', 'Surakarta'),
('M005', 'Eko Prasetyo', 'Klaten');


INSERT INTO DOSEN (NIP, Nama, Alamat) VALUES
('D001', 'Dr. Ahmad', 'Solo'),
('D002', 'Dr. Budi', 'Yogyakarta'),
('D003', 'Dr. Citra', 'Semarang'),
('D004', 'Dr. Dewi', 'Surakarta'),
('D005', 'Dr. Eko', 'Klaten');


INSERT INTO MATKUL (KodeMK, NamaMK, SKS, Semester) VALUES
('MK001', 'Basis Data', 3, 2),
('MK002', 'Algoritma', 3, 1),
('MK003', 'Struktur Data', 3, 3),
('MK004', 'Pemrograman Web', 2, 4),
('MK005', 'Machine Learning', 3, 5);


INSERT INTO KULIAH (NIM, NIP, KodeMK, Nilai) VALUES
('M001', 'D001', 'MK001', 3.50),
('M002', 'D002', 'MK002', 3.75),
('M003', 'D003', 'MK003', 3.20),
('M004', 'D004', 'MK004', 3.90),
('M005', 'D005', 'MK005', 3.60);