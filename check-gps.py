import os
import datetime
from collections import defaultdict
from thirdi_utils import get_gps_coordinates_in_decimal
from PIL import Image, UnidentifiedImageError

def analyze_gps_data():
    # Dictionary to store results by date
    results = defaultdict(lambda: {"with_gps": 0, "without_gps": 0, "corrupted": 0})
    
    # Get all folders in images directory
    image_folders = sorted([d for d in os.listdir("images") if os.path.isdir(os.path.join("images", d))])
    
    # Process each folder
    total_with_gps = 0
    total_without_gps = 0
    total_corrupted = 0
    
    for folder in image_folders:
        folder_path = os.path.join("images", folder)
        print(f"\nProcessing folder: {folder}")
        
        # Get all jpg files in the folder
        image_files = [f for f in os.listdir(folder_path) if f.endswith('.jpg') and not f.startswith('.')]
        folder_with_gps = 0
        folder_without_gps = 0
        folder_corrupted = 0
        
        # Process each image
        for image_file in image_files:
            image_path = os.path.join(folder_path, image_file)
            
            try:
                # Get GPS coordinates
                lat, lon = get_gps_coordinates_in_decimal(image_path)
                
                # Parse date from folder name (format: MM-DD-YYYY)
                date = datetime.datetime.strptime(folder, "%m-%d-%Y").strftime("%Y-%m-%d")
                
                # Update counts
                if lat is not None and lon is not None:
                    results[date]["with_gps"] += 1
                    folder_with_gps += 1
                    total_with_gps += 1
                else:
                    results[date]["without_gps"] += 1
                    folder_without_gps += 1
                    total_without_gps += 1
            except (UnidentifiedImageError, OSError) as e:
                print(f"  Error processing {image_file}: {str(e)}")
                date = datetime.datetime.strptime(folder, "%m-%d-%Y").strftime("%Y-%m-%d")
                results[date]["corrupted"] += 1
                folder_corrupted += 1
                total_corrupted += 1
        
        # Print folder summary
        total_images = folder_with_gps + folder_without_gps + folder_corrupted
        with_gps_percent = (folder_with_gps / total_images * 100) if total_images > 0 else 0
        print(f"  Total images: {total_images}")
        print(f"  With GPS: {folder_with_gps} ({with_gps_percent:.1f}%)")
        print(f"  Without GPS: {folder_without_gps}")
        if folder_corrupted > 0:
            print(f"  Corrupted: {folder_corrupted}")
    
    # Print final summary
    print("\nFinal Summary:")
    total_images = total_with_gps + total_without_gps + total_corrupted
    total_with_gps_percent = (total_with_gps / total_images * 100) if total_images > 0 else 0
    print(f"Total images processed: {total_images}")
    print(f"Total with GPS: {total_with_gps} ({total_with_gps_percent:.1f}%)")
    print(f"Total without GPS: {total_without_gps}")
    if total_corrupted > 0:
        print(f"Total corrupted: {total_corrupted}")
    
    return results

def write_csv_report(results):
    # Write results to CSV
    with open("gps_analysis.csv", "w") as f:
        # Write header
        f.write("date,images_with_gps,images_without_gps,corrupted_images\n")
        
        # Write data for each date
        for date in sorted(results.keys()):
            data = results[date]
            f.write(f"{date},{data['with_gps']},{data['without_gps']},{data['corrupted']}\n")

def main():
    print("Starting GPS data analysis...")
    results = analyze_gps_data()
    write_csv_report(results)
    print("\nAnalysis complete. Results written to gps_analysis.csv")

if __name__ == "__main__":
    main() 