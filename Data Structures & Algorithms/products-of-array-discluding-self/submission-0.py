class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1;
        non_zero_product = 1;
        num_zeroes = 0;
        products = list();
        for num in nums:
            product *= num;
            if num == 0:
                num_zeroes+=1;
            else:
                non_zero_product *= num;

        if num_zeroes == 0 :
            for num in nums:
                products.append(int(product/num));
        elif num_zeroes == 1:
            for num in nums:
                if num == 0:
                    products.append(non_zero_product)
                else:
                    products.append(0);
        elif num_zeroes > 1:
            products = [0 for num in nums]
        return products        