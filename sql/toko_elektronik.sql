-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jun 22, 2026 at 05:04 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `toko_elektronik`
--

-- --------------------------------------------------------

--
-- Table structure for table `products`
--

CREATE TABLE `products` (
  `id` int(11) NOT NULL,
  `nama_produk` varchar(100) NOT NULL,
  `kategori` varchar(50) NOT NULL,
  `harga` decimal(10,2) NOT NULL,
  `stok` int(11) NOT NULL,
  `created_at` timestamp NOT NULL DEFAULT current_timestamp(),
  `image_path` varchar(500) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `products`
--

INSERT INTO `products` (`id`, `nama_produk`, `kategori`, `harga`, `stok`, `created_at`, `image_path`) VALUES
(1, 'Mouse RGB Wireless', 'Mouse', 150000.00, 19, '2026-06-21 21:17:20', 'images/mouse.jpg'),
(2, 'Keyboard Mechanical RGB', 'Keyboard', 200000.00, 15, '2026-06-21 21:17:20', 'images/keyboard.jpg'),
(3, 'Earphone Bluetooth', 'Audio', 99000.00, 30, '2026-06-21 21:17:20', 'images/earphone.jpg'),
(4, 'Flashdisk 128GB', 'Storage', 85000.00, 23, '2026-06-21 21:17:20', 'images/flashdisk.jpg'),
(5, 'Speaker Mini USB', 'Audio', 175000.00, 10, '2026-06-21 21:17:20', 'images/speaker.jpg'),
(7, 'Extender USB', 'USB', 300000.00, 8, '2026-06-22 00:30:40', 'images/extender.jpg');

-- --------------------------------------------------------

--
-- Table structure for table `transactions`
--

CREATE TABLE `transactions` (
  `id` int(11) NOT NULL,
  `user_id` int(11) NOT NULL,
  `product_id` int(11) NOT NULL,
  `qty` int(11) NOT NULL,
  `total_belanja` decimal(10,2) NOT NULL,
  `voucher_status` enum('Valid','Tidak Valid') DEFAULT 'Tidak Valid',
  `diskon_persen` int(11) DEFAULT 0,
  `total_bayar` decimal(10,2) NOT NULL,
  `tanggal` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `transactions`
--

INSERT INTO `transactions` (`id`, `user_id`, `product_id`, `qty`, `total_belanja`, `voucher_status`, `diskon_persen`, `total_bayar`, `tanggal`) VALUES
(1, 3, 1, 2, 300000.00, 'Valid', 20, 240000.00, '2026-06-21 23:07:29'),
(2, 3, 1, 1, 150000.00, 'Valid', 15, 127500.00, '2026-06-21 23:17:49'),
(3, 4, 7, 2, 600000.00, 'Valid', 30, 420000.00, '2026-06-22 00:32:28'),
(4, 4, 4, 2, 170000.00, 'Valid', 25, 127500.00, '2026-06-22 00:32:30');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `id` int(11) NOT NULL,
  `username` varchar(50) NOT NULL,
  `password` varchar(255) NOT NULL,
  `role` enum('admin','customer') NOT NULL DEFAULT 'customer',
  `member_type` enum('Non Member','Silver','Gold') NOT NULL DEFAULT 'Non Member',
  `created_at` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`id`, `username`, `password`, `role`, `member_type`, `created_at`) VALUES
(1, 'admin', '01bd2176c2ef0dace0102f824a160f150b72ec7e0e3c25035631891b47f72a88', 'admin', 'Gold', '2026-06-21 21:16:09'),
(3, 'mast', '20252388f537f79c219ba55c7298ef6827a0f1f3b9610d40970fb2c60d9d2ee2', 'customer', 'Silver', '2026-06-21 22:37:48'),
(4, 'noivy', '6c9ee9b21d05f2574894374e7147218056688015c75238970a8e7a959038b58c', 'customer', 'Gold', '2026-06-22 00:32:08');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `products`
--
ALTER TABLE `products`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `transactions`
--
ALTER TABLE `transactions`
  ADD PRIMARY KEY (`id`),
  ADD KEY `user_id` (`user_id`),
  ADD KEY `product_id` (`product_id`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `products`
--
ALTER TABLE `products`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `transactions`
--
ALTER TABLE `transactions`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `transactions`
--
ALTER TABLE `transactions`
  ADD CONSTRAINT `transactions_ibfk_1` FOREIGN KEY (`user_id`) REFERENCES `users` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `transactions_ibfk_2` FOREIGN KEY (`product_id`) REFERENCES `products` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
