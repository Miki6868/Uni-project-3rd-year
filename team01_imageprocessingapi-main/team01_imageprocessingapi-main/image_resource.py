# image_resource.py
import cv2
import cv2 as cv
import numpy as np
from flask import request, make_response
from flask_restful import Resource
import base64
from flask import jsonify
from pyzbar.pyzbar import decode


class Images(Resource):

    def get(self):
        return {"message": "Use POST to upload an image or multiple images."}

    def post(self):
        # Check if multiple images or a single image
        images = request.files.getlist('image')
        if not images:
            print("No image file provided")
            return {"message": "No image file provided"}, 400

        # Validate each image
        filenames = []
        np_images = []
        for image in images:
            if image.filename == '':
                return {"message": "No selected file in one of the images"}, 400

            # Read each image from the file stream
            np_img = np.frombuffer(image.read(), np.uint8)
            img = cv.imdecode(np_img, cv.IMREAD_COLOR)
            if img is None:
                print(f"Failed to decode image: {image.filename}")
                return {"message": f"Invalid image file: {image.filename}"}, 400

            np_images.append(img)
            filenames.append(image.filename)

         # Retrieve query parameters
        processing_type = request.args.get('type')
        
        #print("Processing type:", processing_type)  # Debug output
        #print("User input:", user_input)            # Debug outputbarcode matching

        if processing_type == 'grayscale':
            # Process all images as grayscale if there are multiple images

            return self.convert_images_to_grayscale(np_images, filenames)
            # Process single grayscale image


        elif processing_type == 'extract_red':
            # Extract red color for single image
            return self.extract_red_color(np_images, filenames)
        elif processing_type == 'detect_shapes':
            return self.shapes_detection(np_images, filenames)
        elif processing_type == 'read_barcode':
            user_input = request.args.get('user_input')
            return self.read_barcode(np_images, filenames, user_input)

        else:
            return {"message": "Unknown processing type"}, 400

    def convert_images_to_grayscale(self, images, filenames):
        responses = []
        for img, filename in zip(images, filenames):
            # Convert image to grayscale
            gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

            # Encode the grayscale image to PNG format
            _, buffer = cv.imencode('.png', gray)

            # Convert the buffer to a base64 string
            img_base64 = base64.b64encode(buffer).decode('utf-8')
            responses.append({
                "filename": f"grayscale_{filename}",
                "image": img_base64
            })

        return jsonify(responses)

    def extract_red_color(self, images, filenames):
        responses = []
        for img, filename in zip(images, filenames):
            # Convert to HSV color space
            hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)

            # Define red color range
            lower_red_1 = np.array([0, 120, 70])
            upper_red_1 = np.array([10, 255, 255])
            lower_red_2 = np.array([170, 120, 70])
            upper_red_2 = np.array([180, 255, 255])

            # Create masks and combine them
            mask1 = cv.inRange(hsv, lower_red_1, upper_red_1)
            mask2 = cv.inRange(hsv, lower_red_2, upper_red_2)
            mask = mask1 | mask2

            # Apply the mask to extract the red parts
            result = cv.bitwise_and(img, img, mask=mask)

            # Encode the grayscale image to PNG format
            _, buffer = cv.imencode('.png', result)

            # Convert the buffer to a base64 string
            img_base64 = base64.b64encode(buffer).decode('utf-8')
            responses.append({
                "filename": f"grayscale_{filename}",
                "image": img_base64
            })

        return jsonify(responses)

    def shapes_detection(self, images, filenames):
        responses = []
        for img, filename in zip(images, filenames):
            # Convert the image to grayscale and apply thresholding
            gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
            _, threshold = cv.threshold(gray, 127, 255, cv.THRESH_BINARY)

            # Find contours
            contours, _ = cv.findContours(threshold, cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)

            # Loop over each contour for shape detection
            for contour in contours:
                if cv.contourArea(contour) < 100:  # Skip small contours
                    continue

                # Approximate the contour to identify shapes
                approx = cv.approxPolyDP(contour, 0.01 * cv.arcLength(contour, True), True)
                cv.drawContours(img, [approx], 0, (0, 0, 255), 2)

                # Calculate the center of the contour for labeling
                M = cv.moments(contour)
                if M["m00"] != 0:
                    cX = int(M["m10"] / M["m00"])
                    cY = int(M["m01"] / M["m00"])
                else:
                    cX, cY = 0, 0  # Avoid division by zero

                # Identify and label shapes based on number of vertices in the contour
                if len(approx) == 3:
                    shape_name = "Triangle"
                elif len(approx) == 4:
                    (x, y, w, h) = cv.boundingRect(approx)
                    aspect_ratio = float(w) / h
                    shape_name = "Square" if 0.95 <= aspect_ratio <= 1.05 else "Rectangle"
                elif len(approx) == 5:
                    shape_name = "Pentagon"
                elif len(approx) == 6:
                    shape_name = "Hexagon"
                else:
                    shape_name = "Circle"

                # Put the shape name text on the image
                cv.putText(img, shape_name, (cX, cY), cv.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)

            # Encode the processed image to PNG format
            _, buffer = cv.imencode('.png', img)

            # Convert the buffer to a base64 string
            img_base64 = base64.b64encode(buffer).decode('utf-8')
            responses.append({
                "filename": f"shapes_{filename}",
                "image": img_base64
            })

        return jsonify(responses)

    # def read_barcode(self, images, filenames):
    #     responses = []
    #     for img, filename in zip(images, filenames):
    #         # Convert image to grayscale
    #         barcodes = decode(img)
    #
    #         # Encode the grayscale image to PNG format
    #         _, buffer = cv.imencode('.png', barcodes)
    #
    #         # Convert the buffer to a base64 string
    #         img_base64 = base64.b64encode(buffer).decode('utf-8')
    #         responses.append({
    #             "filename": f"grayscale_{filename}",
    #             "image": img_base64
    #         })
    #
    #     return jsonify(responses)

    def read_barcode(self, images, filenames, user_input):
        
        #print("User input in read_barcode:", user_input)
        #print("Filenames:", filenames)
        #print("Number of images received:", len(images))
        #print("Received user_input:", user_input)
        responses = []
        for img, filename in zip(images, filenames):
            if img is None:
                return {"message": f"Image '{filename}' is invalid or could not be decoded."}, 400
            
            # Decode barcodes from the image
            barcodes = decode(img)

            # Prepare match results for each detected barcode
            match_found = False
            barcode_data = []
            
            for barcode in barcodes:
                data = barcode.data.decode("utf-8")
                barcode_info = {
                    "data": data,
                    "type": barcode.type
                }
                barcode_data.append(barcode_info)

                # Check if the decoded data matches the user input
                if data == user_input:
                    match_found = True

            # Encode the image to base64 for JSON response
            _, buffer = cv2.imencode('.png', img)
            img_base64 = base64.b64encode(buffer).decode('utf-8')

            responses.append({
                "filename": filename,
                "barcodes": barcode_data,
                "match_found": match_found,
                "image": img_base64
            })

        return jsonify(responses)
