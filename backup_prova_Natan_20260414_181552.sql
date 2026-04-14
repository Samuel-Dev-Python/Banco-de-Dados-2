-- MySQL dump 10.13  Distrib 9.6.0, for Linux (x86_64)
--
-- Host: localhost    Database: prova_Natan
-- ------------------------------------------------------
-- Server version	9.6.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
SET @MYSQLDUMP_TEMP_LOG_BIN = @@SESSION.SQL_LOG_BIN;
SET @@SESSION.SQL_LOG_BIN= 0;

--
-- GTID state at the beginning of the backup 
--

SET @@GLOBAL.GTID_PURGED=/*!80000 '+'*/ 'f657d6b9-1e4f-11f1-a8c8-022afe516dcf:1-401';

--
-- Table structure for table `Alunos`
--

DROP TABLE IF EXISTS `Alunos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Alunos` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nome` varchar(50) NOT NULL,
  `sexo` enum('M','F') NOT NULL,
  `campus` varchar(30) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=11 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Alunos`
--

LOCK TABLES `Alunos` WRITE;
/*!40000 ALTER TABLE `Alunos` DISABLE KEYS */;
INSERT INTO `Alunos` VALUES (1,'Ana','F','goianesia'),(2,'Bruno','M','goianesia'),(3,'Carlos','M','goianesia'),(4,'Daniela','F','goianesia'),(5,'Eduardo','M','goianesia'),(6,'Fernanda','F','anapolis'),(7,'Gabriel','M','anapolis'),(8,'Helena','F','anapolis'),(9,'Igor','M','anapolis'),(10,'Julia','F','anapolis');
/*!40000 ALTER TABLE `Alunos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Cursos`
--

DROP TABLE IF EXISTS `Cursos`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Cursos` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nome` varchar(30) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Cursos`
--

LOCK TABLES `Cursos` WRITE;
/*!40000 ALTER TABLE `Cursos` DISABLE KEYS */;
INSERT INTO `Cursos` VALUES (1,'ADS'),(2,'SI'),(3,'CC');
/*!40000 ALTER TABLE `Cursos` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Disciplinas`
--

DROP TABLE IF EXISTS `Disciplinas`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Disciplinas` (
  `id` int NOT NULL AUTO_INCREMENT,
  `nome` varchar(30) NOT NULL,
  `vagas` int NOT NULL,
  `curso_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `curso_id` (`curso_id`),
  CONSTRAINT `Disciplinas_ibfk_1` FOREIGN KEY (`curso_id`) REFERENCES `Cursos` (`id`),
  CONSTRAINT `check_vagas_positivas` CHECK ((`vagas` >= 0))
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Disciplinas`
--

LOCK TABLES `Disciplinas` WRITE;
/*!40000 ALTER TABLE `Disciplinas` DISABLE KEYS */;
INSERT INTO `Disciplinas` VALUES (1,'POO',7,2),(2,'BD',4,3),(3,'SO',5,3),(4,'REDES',4,3);
/*!40000 ALTER TABLE `Disciplinas` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `Matriculas`
--

DROP TABLE IF EXISTS `Matriculas`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `Matriculas` (
  `id` int NOT NULL AUTO_INCREMENT,
  `aluno_id` int NOT NULL,
  `disciplina_id` int NOT NULL,
  `semestre` varchar(6) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `aluno_id` (`aluno_id`),
  KEY `disciplina_id` (`disciplina_id`),
  CONSTRAINT `Matriculas_ibfk_1` FOREIGN KEY (`aluno_id`) REFERENCES `Alunos` (`id`),
  CONSTRAINT `Matriculas_ibfk_2` FOREIGN KEY (`disciplina_id`) REFERENCES `Disciplinas` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=31 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `Matriculas`
--

LOCK TABLES `Matriculas` WRITE;
/*!40000 ALTER TABLE `Matriculas` DISABLE KEYS */;
INSERT INTO `Matriculas` VALUES (2,4,3,'20251'),(3,8,3,'20231'),(4,3,2,'20191'),(5,3,4,'20231'),(6,7,2,'20172'),(7,2,3,'20242'),(8,4,1,'20241'),(9,3,4,'20241'),(10,9,2,'20192'),(11,2,2,'20252'),(12,2,3,'20232'),(13,4,4,'20262'),(14,5,4,'20181'),(15,2,1,'20222'),(16,9,1,'20241'),(17,8,4,'20192'),(18,1,2,'20242'),(19,7,2,'20161'),(20,3,3,'20191'),(21,1,1,'20252'),(22,1,1,'20252'),(23,1,1,'20252'),(24,1,1,'20252'),(25,1,1,'20252'),(26,1,1,'20252'),(27,1,1,'20252'),(28,1,1,'20252'),(29,1,1,'20252'),(30,1,1,'20252');
/*!40000 ALTER TABLE `Matriculas` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `alunos_anapolis`
--

DROP TABLE IF EXISTS `alunos_anapolis`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `alunos_anapolis` (
  `id` int NOT NULL DEFAULT '0',
  `nome` varchar(50) NOT NULL,
  `sexo` enum('M','F') NOT NULL,
  `campus` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `alunos_anapolis`
--

LOCK TABLES `alunos_anapolis` WRITE;
/*!40000 ALTER TABLE `alunos_anapolis` DISABLE KEYS */;
INSERT INTO `alunos_anapolis` VALUES (6,'Fernanda','F','anapolis'),(7,'Gabriel','M','anapolis'),(8,'Helena','F','anapolis'),(9,'Igor','M','anapolis'),(10,'Julia','F','anapolis');
/*!40000 ALTER TABLE `alunos_anapolis` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Temporary view structure for view `alunos_global`
--

DROP TABLE IF EXISTS `alunos_global`;
/*!50001 DROP VIEW IF EXISTS `alunos_global`*/;
SET @saved_cs_client     = @@character_set_client;
/*!50503 SET character_set_client = utf8mb4 */;
/*!50001 CREATE VIEW `alunos_global` AS SELECT 
 1 AS `id`,
 1 AS `nome`,
 1 AS `sexo`,
 1 AS `campus`*/;
SET character_set_client = @saved_cs_client;

--
-- Table structure for table `alunos_goianesia`
--

DROP TABLE IF EXISTS `alunos_goianesia`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `alunos_goianesia` (
  `id` int NOT NULL DEFAULT '0',
  `nome` varchar(50) NOT NULL,
  `sexo` enum('M','F') NOT NULL,
  `campus` varchar(30) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `alunos_goianesia`
--

LOCK TABLES `alunos_goianesia` WRITE;
/*!40000 ALTER TABLE `alunos_goianesia` DISABLE KEYS */;
INSERT INTO `alunos_goianesia` VALUES (1,'Ana','F','goianesia'),(2,'Bruno','M','goianesia'),(3,'Carlos','M','goianesia'),(4,'Daniela','F','goianesia'),(5,'Eduardo','M','goianesia');
/*!40000 ALTER TABLE `alunos_goianesia` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Final view structure for view `alunos_global`
--

/*!50001 DROP VIEW IF EXISTS `alunos_global`*/;
/*!50001 SET @saved_cs_client          = @@character_set_client */;
/*!50001 SET @saved_cs_results         = @@character_set_results */;
/*!50001 SET @saved_col_connection     = @@collation_connection */;
/*!50001 SET character_set_client      = utf8mb4 */;
/*!50001 SET character_set_results     = utf8mb4 */;
/*!50001 SET collation_connection      = utf8mb4_0900_ai_ci */;
/*!50001 CREATE ALGORITHM=UNDEFINED */
/*!50013 DEFINER=`root`@`%` SQL SECURITY DEFINER */
/*!50001 VIEW `alunos_global` AS select `alunos_goianesia`.`id` AS `id`,`alunos_goianesia`.`nome` AS `nome`,`alunos_goianesia`.`sexo` AS `sexo`,`alunos_goianesia`.`campus` AS `campus` from `alunos_goianesia` union all select `alunos_anapolis`.`id` AS `id`,`alunos_anapolis`.`nome` AS `nome`,`alunos_anapolis`.`sexo` AS `sexo`,`alunos_anapolis`.`campus` AS `campus` from `alunos_anapolis` */;
/*!50001 SET character_set_client      = @saved_cs_client */;
/*!50001 SET character_set_results     = @saved_cs_results */;
/*!50001 SET collation_connection      = @saved_col_connection */;
SET @@SESSION.SQL_LOG_BIN = @MYSQLDUMP_TEMP_LOG_BIN;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-04-14 21:15:52
