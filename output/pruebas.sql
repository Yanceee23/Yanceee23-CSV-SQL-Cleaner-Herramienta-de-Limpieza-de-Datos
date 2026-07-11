-- ============================================================
-- Script SQL Server generado automaticamente
-- Tabla    : pruebas
-- Archivo  : test_datos.csv
-- Fecha    : 23/06/2026 22:41:27
-- ============================================================

IF OBJECT_ID(N'dbo.pruebas', N'U') IS NOT NULL
    DROP TABLE dbo.pruebas;
GO

CREATE TABLE dbo.pruebas (
    [nombre] VARCHAR(50) NOT NULL,
    [edad] INT NOT NULL,
    [salario] VARCHAR(50) NOT NULL,
    [ciudad] VARCHAR(50) NOT NULL,
    [email] VARCHAR(50) NOT NULL,
    [fecha_ingreso] VARCHAR(50) NOT NULL
);
GO

INSERT INTO dbo.pruebas VALUES (N'Juan Perez', 28.0, N'1500.50', N'San Salvador', N'juan@mail.com', N'2022-01-15');
INSERT INTO dbo.pruebas VALUES (N'Maria Lopez', 0.0, N'2000.00', N'Santa Ana', N'maria@mail.com', N'2021-06-30');
INSERT INTO dbo.pruebas VALUES (N'Carlos Gomez', 35.0, N'1800.75', N'San Miguel', N'0', N'2020-03-10');
INSERT INTO dbo.pruebas VALUES (N'Ana Martinez', 42.0, N'abc', N'Sonsonate', N'ana@mail.com', N'2019-11-22');
INSERT INTO dbo.pruebas VALUES (N'Luis Torres', 29.0, N'1200.00', N'0', N'luis@mail.com', N'0');
INSERT INTO dbo.pruebas VALUES (N'0', 31.0, N'900.00', N'Usulutan', N'pedro@mail.com', N'2023-04-05');
INSERT INTO dbo.pruebas VALUES (N'Sofia Ramos', 25.0, N'1650.00', N'San Salvador', N'sofia@mail.com', N'2022-08-18');
INSERT INTO dbo.pruebas VALUES (N'Roberto Diaz', 0.0, N'2100.00', N'Santa Ana', N'0', N'2018-07-14');
INSERT INTO dbo.pruebas VALUES (N'Carmen Siguenza', 33.0, N'1750.00', N'Ahuachapan', N'carmen@mail.com', N'2021-09-01');
INSERT INTO dbo.pruebas VALUES (N'', 27.0, N'850.00', N'La Libertad', N'0', N'2023-01-20');
INSERT INTO dbo.pruebas VALUES (N'Jorge Melara', 45.0, N'0', N'San Salvador', N'jorge@mail.com', N'2017-05-11');
INSERT INTO dbo.pruebas VALUES (N'Gabriela Rivas', 30.0, N'1950.00', N'Cuscatlan', N'gabriela@mail.com', N'0');
INSERT INTO dbo.pruebas VALUES (N'Nelson Portillo', 0.0, N'1100.00', N'Chalatenango', N'nelson@mail.com', N'2022-11-03');
INSERT INTO dbo.pruebas VALUES (N'Wendy Flores', 26.0, N'1300.75', N'San Vicente', N'wendy@mail.com', N'2023-07-15');
INSERT INTO dbo.pruebas VALUES (N'0', 0.0, N'0', N'0', N'0', N'0');
INSERT INTO dbo.pruebas VALUES (N'Ernesto Campos', 52.0, N'3200.00', N'San Salvador', N'ernesto@mail.com', N'2015-02-28');

GO
-- Total registros: 16
-- ============================================================