class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums: number[]): boolean {

        // Outer for loop to iterate over every number inside of the array 
        for(let i = 0; i < nums.length; i++) {
            // Inner for loop to iterate over every index in the array,
            // whole loop iterates while outer loop goes number by number
            for(let j = i + 1; j < nums.length; j++) {
                // check if the nums index of the outer loop and inner
                // loop are equal to one another if so there is a duplicate and
                // we return true
                if(nums[i] === nums[j]){
                    return true;
                }
            }
        }
        // Loop is broken out without finding a duplicate so we return false
        return false;

        // Time Complexity is O(n^2)
        // This is Big O of n squared as it this has an outer
        // and inner for loop iterating over each number is the 
        // list at worst case twice
    }
}
