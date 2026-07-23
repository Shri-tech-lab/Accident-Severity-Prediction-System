-- phpMyAdmin SQL Dump
-- version 2.11.6
-- http://www.phpmyadmin.net
--
-- Host: localhost
-- Generation Time: Apr 16, 2026 at 10:14 AM
-- Server version: 5.0.51
-- PHP Version: 5.2.6

SET SQL_MODE="NO_AUTO_VALUE_ON_ZERO";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8 */;

--
-- Database: `1accidentlocapolicedb`
--

-- --------------------------------------------------------

--
-- Table structure for table `hospitaltb`
--

CREATE TABLE `hospitaltb` (
  `id` bigint(50) NOT NULL auto_increment,
  `hname` varchar(250) NOT NULL,
  `mobile` varchar(250) NOT NULL,
  `email` varchar(250) NOT NULL,
  `address` varchar(500) NOT NULL,
  `latitude` varchar(250) NOT NULL,
  `longitude` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=3 ;

--
-- Dumping data for table `hospitaltb`
--

INSERT INTO `hospitaltb` (`id`, `hname`, `mobile`, `email`, `address`, `latitude`, `longitude`) VALUES
(1, 'kmc', '9843184064', 'fantasypythonprojects@gmail.com', 'Trichy', '10.803082699652526', '78.69199575475155'),
(2, 'tmc', '9843184064', 'shrinithi.789@gmail.com', 'Trichy', '11.803082699652526', '79.69199575475155');

-- --------------------------------------------------------

--
-- Table structure for table `policetb`
--

CREATE TABLE `policetb` (
  `id` bigint(50) NOT NULL auto_increment,
  `hname` varchar(250) NOT NULL,
  `mobile` varchar(250) NOT NULL,
  `email` varchar(250) NOT NULL,
  `address` varchar(500) NOT NULL,
  `latitude` varchar(250) NOT NULL,
  `longitude` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `policetb`
--

INSERT INTO `policetb` (`id`, `hname`, `mobile`, `email`, `address`, `latitude`, `longitude`) VALUES
(1, 'Kaval', '9897885578', 'fantasypythonproject2@gmail.com', 'Trichy', '10.71', '78.5989');

-- --------------------------------------------------------

--
-- Table structure for table `regtb`
--

CREATE TABLE `regtb` (
  `id` bigint(20) NOT NULL auto_increment,
  `Name` varchar(250) NOT NULL,
  `Mobile` varchar(250) NOT NULL,
  `Email` varchar(250) NOT NULL,
  `Address` varchar(500) NOT NULL,
  `UserName` varchar(250) NOT NULL,
  `Password` varchar(250) NOT NULL,
  PRIMARY KEY  (`id`)
) ENGINE=InnoDB  DEFAULT CHARSET=latin1 AUTO_INCREMENT=2 ;

--
-- Dumping data for table `regtb`
--

INSERT INTO `regtb` (`id`, `Name`, `Mobile`, `Email`, `Address`, `UserName`, `Password`) VALUES
(1, 'mark', '9843184064', 'shrinithi.789@gmail.com', 'trichy', 'mark', 'mark');
